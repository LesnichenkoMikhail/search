from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/clip-ViT-B-32"


model = SentenceTransformer(MODEL_NAME)


def create_embedding(text: str):
    """
    Создает нормализованный CLIP text embedding
    размерность: 512
    """

    embedding = model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding.tolist()