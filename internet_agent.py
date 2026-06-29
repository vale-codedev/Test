import argparse
import os
import sys

from openai import OpenAI


DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")


def ask_agent(question: str, model: str = DEFAULT_MODEL) -> str:
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Falta configurar la variable de entorno OPENAI_API_KEY.")

    client = OpenAI()
    response = client.responses.create(
        model=model,
        tools=[{"type": "web_search_preview"}],
        input=[
            {
                "role": "system",
                "content": (
                    "Eres un agente de investigacion. Usa internet cuando la pregunta "
                    "requiera informacion actual y responde de forma clara y concisa."
                ),
            },
            {"role": "user", "content": question},
        ],
    )

    return response.output_text


def interactive_loop(model: str) -> None:
    print("Agente con internet. Escribe 'salir' para terminar.")
    while True:
        question = input("\nConsulta> ").strip()
        if question.lower() in {"salir", "exit", "quit"}:
            break
        if not question:
            continue
        try:
            print("\n" + ask_agent(question, model=model))
        except Exception as exc:
            print(f"Error: {exc}", file=sys.stderr)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Consulta a un agente Python con acceso a internet."
    )
    parser.add_argument("question", nargs="*", help="Pregunta para el agente.")
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=f"Modelo a usar. Por defecto: {DEFAULT_MODEL}",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    question = " ".join(args.question).strip()

    if question:
        print(ask_agent(question, model=args.model))
    else:
        interactive_loop(model=args.model)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
