from embedding import create_embedding
from search import search


def main():

    query = input(
        "Введите запрос: "
    )


    embedding = create_embedding(
        query
    )


    results = search(
        embedding
    )


    print("\nРезультаты:\n")


    for item in results:

        print(
            item["external_id"],
            "distance:",
            round(item["distance"], 4)
        )


if __name__ == "__main__":
    main()