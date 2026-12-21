
import streamlit as st
import os
import tempfile

from src.document_loader import load_document
from src.text_cleaner import clean_text
from src.chunking import split_text
from src.document_indexer import index_local_documents


# Configuration
st.set_page_config(
    page_title="RAG Course Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 RAG Course Assistant")
st.write("Votre assistant intelligent pour interroger vos cours.")


# =====================================
# 1. INDEXATION DES DOCUMENTS LOCAUX
# =====================================

st.divider()
st.subheader("📂 Documents locaux")

if st.button("Indexer les documents de data/documents"):

    with st.spinner("Indexation des documents locaux..."):
        try:
            message = index_local_documents()
            st.success(message)

        except Exception as e:
            st.error(f"Erreur pendant l'indexation : {e}")


# =====================================
# 2. IMPORTATION DE DOCUMENTS
# =====================================

st.divider()
st.subheader("📤 Importer de nouveaux documents")

uploaded_files = st.file_uploader(
    "Choisissez vos documents PDF ou DOCX",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

if st.button("Indexer les documents importés"):

    if not uploaded_files:
        st.warning("Veuillez importer au moins un document.")

    else:
        from src.retrieval import index_chunks

        for uploaded_file in uploaded_files:

            suffix = os.path.splitext(uploaded_file.name)[1]

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=suffix
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            try:
                pages = load_document(temp_path)
                total_chunks = 0

                for page_data in pages:

                    text = clean_text(page_data["text"])

                    if not text.strip():
                        continue

                    chunks = split_text(text)

                    index_chunks(
                        chunks,
                        source=uploaded_file.name,
                        page=page_data["page"]
                    )

                    total_chunks += len(chunks)

                st.success(
                    f"{uploaded_file.name} : "
                    f"{total_chunks} passages indexés."
                )

            except Exception as e:
                st.error(
                    f"Erreur avec {uploaded_file.name} : {e}"
                )

            finally:
                if os.path.exists(temp_path):
                    os.remove(temp_path)


# =====================================
# 3. QUESTIONS / REPONSES RAG
# =====================================

st.divider()
st.subheader("💬 Posez vos questions sur vos cours")

question = st.text_input(
    "Votre question :",
    placeholder="Exemple : Qu'est-ce que React ?"
)

if st.button("Obtenir une réponse"):

    if not question.strip():
        st.warning("Veuillez saisir une question.")

    else:
        with st.spinner("Recherche et génération de la réponse..."):

            try:
                from src.rag_pipeline import answer_question

                result = answer_question(question)

                st.markdown("### 🧠 Réponse")
                st.write(result["answer"])

                st.markdown("### 📚 Sources")

                if result["sources"]:

                    for source in result["sources"]:
                        st.write(
                            f"- Document : {source['source']} "
                            f"| Page : {source['page']}"
                        )

                else:
                    st.info("Aucune source trouvée.")

            except Exception as e:
                st.error(
                    f"Une erreur est survenue : {e}"
                )
