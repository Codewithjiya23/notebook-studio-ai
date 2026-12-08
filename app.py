                if notebook.get("summary"):
                    with st.expander("Notebook summary", expanded=True):
                        st.markdown(notebook["summary"])
                for message in st.session_state.chat_history:
                    with st.chat_message(message["role"]):
                        st.markdown(message["content"])
                question = st.chat_input("Ask anything about this notebook…", disabled=not notebook["sources"])
                if question:
                    st.session_state.chat_history.append({"role": "user", "content": question})
                    with st.chat_message("user"):
                        st.markdown(question)
                    with st.chat_message("assistant"):
                        with st.spinner("Searching your notebook sources..."):
                            try:
                                answer = notebook_answer(question, notebook["sources"])
                                st.markdown(answer)
                                st.session_state.chat_history.append({"role": "assistant", "content": answer})
                            except Exception as exc:
                                st.error(str(exc))
        with studio_tab:
            st.markdown("### Turn your sources into study materials")
            st.write("Generate learning resources grounded in the documents in this notebook.")
            if not notebook["sources"]:
                st.info("Add sources first to unlock Studio.")
            else:
                selected = st.selectbox("Choose a Studio tool", ["Study guide", "FAQs", "Flashcards", "Quiz"])
                if st.button("Generate " + selected.lower(), type="primary"):
                    try:
                        with st.spinner(f"Creating your {selected.lower()}..."):
                            result = make_studio(selected, notebook["sources"])
                            st.session_state.last_studio = {"kind": selected, "content": result, "notebook": notebook["name"]}
                    except Exception as exc:
                        st.error(str(exc))
                result = st.session_state.last_studio
                if result and result.get("notebook") == notebook["name"]:
                    st.markdown("---")
                    st.markdown(f"#### {result['kind']}")
                    st.markdown(result["content"])
                    st.download_button(
                        "Download study material",
                        data=result["content"],
                        file_name=f"{re.sub(r'[^a-zA-Z0-9]+','_',result['kind'].lower())}.md",
                        mime="text/markdown",
                    )

elif mode == "✨ General chat":
    st.markdown("## ✨ General AI chat")
    st.caption("Ask anything. This mode is not restricted to notebook sources.")
    for message in st.session_state.general_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    prompt = st.chat_input("What would you like to explore?")
    if prompt:
        st.session_state.general_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    answer = general_answer(st.session_state.general_history[:-1], prompt)
                    st.markdown(answer)
                    st.session_state.general_history.append({"role": "assistant", "content": answer})
                except Exception as exc:
                    st.error(str(exc))

else:
    st.markdown("## 🌐 Web research")
    st.caption("Search the public web, then use AI to synthesize the returned search snippets.")
    with st.form("research_form"):
        research_prompt = st.text_input("Research question", placeholder="e.g. What are the latest developments in renewable energy storage?")
        research_submit = st.form_submit_button("Search and synthesize", type="primary")
    if research_submit and research_prompt.strip():
        try:
            with st.spinner("Searching the web and preparing a research brief..."):
                answer, results = web_research(research_prompt.strip())
            st.markdown("### Research brief")
            st.markdown(answer)
            st.markdown("### Search results")
            for i, result in enumerate(results, 1):
                st.markdown(f"**[{i}] [{result['title']}]({result['url']})**")
                if result["snippet"]:
                    st.caption(result["snippet"])
        except Exception as exc:
            st.error(f"Research failed: {exc}")

st.markdown("---")
st.caption("Notebook Studio AI · Your notebooks and uploaded text live in the current Streamlit session. Export anything you want to keep.")
