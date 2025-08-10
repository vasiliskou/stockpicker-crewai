#!/usr/bin/env python
import warnings
from datetime import datetime
import argparse

try:
    import gradio as gr
    HAVE_GRADIO = True
except ImportError:
    gr = None
    HAVE_GRADIO = False

from stock_picker.crew import StockPicker

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def kickoff_crew(sector: str):
    inputs = {"sector": sector.strip() or "Technology",
              "current_date": str(datetime.now())}
    result = StockPicker().crew().kickoff(inputs=inputs)
    return result.raw  # keep returning the markdown text

def build_ui():
    with gr.Blocks(
        title="StockPicker",
        css="""
        #title-center { text-align: center; }
        #title-center h1, #title-center h2, #title-center p { margin: 0; }
        """
    ) as demo:
        gr.Markdown("# 📈 StockPicker", elem_id="title-center")  # only this is centered
        gr.Markdown("Find trending companies and pick a winner.")
        sector = gr.Dropdown(
        label="Sector",
        choices=["Technology","Healthcare","Financials","Energy","Industrials",
                    "Materials","Communication Services","Utilities","Real Estate",
                    "Consumer Staples","Consumer Discretionary"],
        value="Technology",
        allow_custom_value=True
    )
        run_btn = gr.Button("Run Stock Picker", variant="primary")

        # ✅ Render Markdown (not a plain textbox)
        output_md = gr.Markdown(value="_(Report will appear here...)_")

        run_btn.click(fn=kickoff_crew, inputs=sector, outputs=output_md)
    return demo

def run_cli(sector: str = "Technology"):
    text = kickoff_crew(sector)
    print("\n\n=== FINAL DECISION ===\n\n")
    print(text)
    return text

# ✅ add this so you can wire a GUI console script
def launch_ui():
    import argparse, sys
    try:
        import gradio as gr
    except ImportError:
        raise RuntimeError("Gradio not installed. `pip install gradio`")

    # parse flags passed to the console script
    parser = argparse.ArgumentParser(prog="run_crew_ui")
    parser.add_argument("--share", action="store_true")
    parser.add_argument("--port", type=int)
    args, _ = parser.parse_known_args(sys.argv[1:])

    demo = build_ui()
    demo.launch(share=args.share, server_port=args.port)


# keep this so `run_crew = stock_picker.main:run` still works
def run():
    """Console entrypoint used by run_crew — defaults to CLI mode."""
    return run_cli()

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--cli", action="store_true", help="Run without UI")
    parser.add_argument("--sector", default="Technology", help="Sector to analyze")
    parser.add_argument("--share", action="store_true", help="Create public Gradio link")
    parser.add_argument("--port", type=int, help="Port for Gradio server")
    args = parser.parse_args()

    if args.cli or not HAVE_GRADIO:
        if not HAVE_GRADIO and not args.cli:
            print("Gradio not installed. Falling back to --cli. Install with: pip install gradio")
        run_cli(args.sector)
    else:
        print(args.share)
        launch_ui(share=args.share, port=args.port)