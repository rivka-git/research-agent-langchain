"""
Gradio UI for NotebookLM-like Research Agent
"""

import gradio as gr
from session import SessionManager

session_manager = SessionManager()


def _empty_state():
    return {"thread_id": None, "sources": [], "awaiting_approval": False}


def msg(content):
    return {"role": "assistant", "content": content}


def start_research(topic, state):
    if not topic.strip():
        yield [], state, gr.update(visible=False), gr.update(visible=False)
        return

    state = _empty_state()
    state["thread_id"] = session_manager.new_thread_id()

    history = [msg(f"🔍 Researching **{topic}**...")]
    yield history, state, gr.update(visible=False), gr.update(visible=False)

    full_response = ""
    all_chunks = []
    try:
        for chunk in session_manager.stream_research(topic, state["thread_id"]):
            all_chunks.append(chunk)
            for node_output in chunk.values():
                for m in node_output.get("messages", []):
                    if hasattr(m, "content") and m.content:
                        content = m.content if isinstance(m.content, str) else str(m.content)
                        full_response += content
            history[-1] = msg(f"🔍 Researching **{topic}**...")
            yield history, state, gr.update(visible=False), gr.update(visible=False)
    except Exception as e:
        history.append(msg(f"❌ Error: {e}"))
        yield history, state, gr.update(visible=False), gr.update(visible=False)
        return

    print("=== FULL RESPONSE ===")
    print(full_response)
    print("=== END ===")

    sources = session_manager.extract_sources_from_chunks(all_chunks)
    if not sources:
        sources = session_manager.parse_sources_from_text(full_response)
    state["sources"] = sources
    state["awaiting_approval"] = True

    if sources:
        history.append(msg(f"✅ Found **{len(sources)} sources**. Select which to include in the summary."))
        choices = [f"{s['title']} — {s['url']}" for s in sources]
        yield history, state, gr.update(visible=True, choices=choices, value=choices), gr.update(visible=True)
    else:
        history.append(msg("⚠️ No structured sources found. Try rephrasing your topic."))
        yield history, state, gr.update(visible=False), gr.update(visible=False)


def generate_summary(selected, state, history):
    if not state.get("thread_id") or not state.get("awaiting_approval"):
        yield history, state
        return

    approved = [
        s for s in state["sources"]
        if f"{s['title']} — {s['url']}" in selected
    ]

    if not approved:
        history.append(msg("⚠️ No sources selected. Please select at least one."))
        yield history, state
        return

    history.append({"role": "user", "content": f"✅ Approved {len(approved)} source(s)."})
    history.append(msg("📝 Generating summary..."))
    yield history, state

    summary = ""
    try:
        for chunk in session_manager.stream_summarize(approved, state["thread_id"]):
            for node_output in chunk.values():
                for m in node_output.get("messages", []):
                    if hasattr(m, "content") and m.content:
                        summary += m.content
                        history[-1] = msg(f"📝 **Summary**\n\n{summary}")
                        yield history, state
    except Exception as e:
        history[-1] = msg(f"❌ Error: {e}")
        yield history, state
        return

    state["awaiting_approval"] = False
    yield history, state


with gr.Blocks(title="🔬 Research Agent") as demo:
    gr.Markdown("# 🔬 NotebookLM-like Research Agent\nEnter a topic → Agent searches the web → You approve sources → Get a summary.")

    state = gr.State(_empty_state())

    with gr.Row():
        topic_input = gr.Textbox(label="Research Topic", placeholder="e.g. Quantum Computing, Climate Change...", scale=4)
        search_btn = gr.Button("🚀 Research", variant="primary", scale=1)

    chatbot = gr.Chatbot(label="Research Progress", height=400)

    with gr.Group(visible=False) as approval_group:
        gr.Markdown("### 📋 Select Sources to Include")
        source_checkboxes = gr.CheckboxGroup(label="Found Sources", choices=[])
        approve_btn = gr.Button("✅ Generate Summary from Selected Sources", variant="primary")

    search_btn.click(
        start_research,
        inputs=[topic_input, state],
        outputs=[chatbot, state, source_checkboxes, approval_group],
    )

    approve_btn.click(
        generate_summary,
        inputs=[source_checkboxes, state, chatbot],
        outputs=[chatbot, state],
    )


if __name__ == "__main__":
    print("🚀 Starting Research Agent UI at http://localhost:7860")
    demo.launch(server_name="0.0.0.0", server_port=7860, share=False, theme=gr.themes.Soft())
