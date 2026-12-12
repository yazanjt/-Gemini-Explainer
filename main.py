from gemini_client import create_model, explain_slide


def main():
    model = create_model()

    slide_text = "Recursion is a function that calls itself."

    explanation = explain_slide(model, slide_text)

    print(explanation)


if __name__ == "__main__":
    main()