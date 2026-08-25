from src.tools import search_web


def main():
    result = search_web.invoke(
        "What is artificial intelligence?"
    )

    print("Tool result:")
    print(result)


if __name__ == "__main__":
    main()