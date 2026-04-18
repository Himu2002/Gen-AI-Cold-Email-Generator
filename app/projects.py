import pandas as pd
import chromadb
import uuid
import os


class Projects:
    def __init__(self, file_path=None):
        if file_path is None:
            base_dir = os.path.dirname(os.path.dirname(__file__))
            file_path = os.path.join("app", "resource", "tech_projects.csv")

        self.file_path = file_path
        self.data = pd.read_csv(self.file_path)
        self.data.columns = self.data.columns.str.strip()

        self.chroma_client = chromadb.PersistentClient('vectorstore')
        self.collection = self.chroma_client.get_or_create_collection(name="projects")

    def load_projects(self):
        if self.collection.count() > 0:
            return  # already loaded

        self.data.columns = self.data.columns.str.strip()

        required_cols = ["Tech Stack", "Project Link"]

        for col in required_cols:
            if col not in self.data.columns:
                raise ValueError(f"Missing column: {col}")

        for _, row in self.data.iterrows():
            if pd.notna(row["Tech Stack"]) and pd.notna(row["Project Link"]):
                self.collection.add(
                    documents=str(row["Tech Stack"]),
                    metadatas={"links": str(row["Project Link"])},
                    ids=[str(uuid.uuid4())]
                )

    def query_links(self, skills):
        if isinstance(skills, list):
            query = " ".join(skills)
        else:
            query = skills

        results = self.collection.query(
            query_texts=[query],
            n_results=2
        )

        return [item["links"] for item in results["metadatas"][0]]