# import faiss
# import numpy as np

# class VectorStore: 

#     def __init__(self, dimension):
        
#         self.index=faiss.IndexFlatL2(
#             dimension
#         )

#         self.texts=[]

#     def add(
#         self,
#         embeddings,
#         texts
#     ):
        
#         self.index.add(
#             np.array(
#                 embeddings,
#                 dtype="float32"
#             )
#         )

#         self.texts.extend(
#             texts
#         )

import faiss
import numpy as np


class VectorStore:

    def __init__(self, dimension):

        # Create an empty FAISS index
        self.index = faiss.IndexFlatL2(
            dimension
        )

        # Store original text chunks
        self.texts = []

    def add(
        self,
        embeddings,
        texts
    ):

        # Store embeddings in FAISS
        self.index.add(
            np.array(
                embeddings,
                dtype="float32"
            )
        )

        # Store original text
        self.texts.extend(
            texts
        )

    def search(
        self,
        query_embedding,
        top_k=5
    ):
        """
        Search the Vector DB and return
        the most similar text chunks.
        """

        # Search similar vectors
        distances, indices = self.index.search(
            np.array(
                [query_embedding],
                dtype="float32"
            ),
            top_k
        )

        results = []

        # Convert vector indexes into text
        for index in indices[0]:

            if index != -1:

                results.append(
                    self.texts[index]
                )

        return results