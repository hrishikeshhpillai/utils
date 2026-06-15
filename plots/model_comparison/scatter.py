import argparse
import sys
import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import matplotlib.image as mpimg


def add_logo(x, y, image_path, ax, zoom=0.1):
    try:
        img = mpimg.imread(image_path)
        imagebox = OffsetImage(img, zoom=zoom)
        
        ab = AnnotationBbox(imagebox, (x, y), frameon = False)
        ax.add_artist(ab)

    except FileNotFoundError:
        print(f"Could not find file in {image_path}. Plotting dot by default")
        ax.scatter(x, y, s=150, edgecolors='black')


def create_plot(args):

    logos = args.logos if args.logos else ["NO_LOGO"] * len(args.models)
    lengths = [len(args.models), len(args.parameters), len(args.scores), len(logos)]
    if len(set(lengths)) > 1:
        print("Error: The number of models, parameters, scores, and logos must be exactly equal.")
        sys.exit(1)
    
    fig, ax = plt.subplots(figsize=(args.width, args.height))

    ax.scatter(args.parameters, args.scores, alpha=0)


    for i in range(len(args.models)):
        add_logo(args.parameters[i], args.scores[i], logos[i], ax, zoom=args.zoom)
        weight = 'bold' if args.models[i] == args.highlight else 'normal'
        ax.text(args.parameters[i] + 0.3, args.scores[i], args.models[i], fontsize=14, va='center', weight=weight)

    ax.set_title(args.title, fontsize=args.fontsize_title)
    ax.set_xlabel(args.xlabel, fontsize=args.fontsize_axes)
    ax.set_ylabel(args.ylabel, fontsize=args.fontsize_axes)

    ax.grid(True, linestyle='--', linewidth=1.5, alpha=0.4)

    ax.set_xlim(min(args.parameters) - 1, max(args.parameters) + 2)
    ax.set_ylim(min(args.scores) - 5, max(args.scores) + 5)

    plt.tight_layout()

    if args.output:
        plt.savefig(args.output)
        print(f"Plot saved successfully to {args.output}")
    else:
        plt.show()


def main():
    parser = argparse.ArgumentParser(description="Generate a modular scatter plot for model performance with image logos.")
    
    # --- Data Arguments ---
    parser.add_argument('--models', nargs='+', required=True, help="List of model names (e.g., Mellow TinyALM).")
    parser.add_argument('--parameters', nargs='+', type=float, required=True, help="List of parameter counts.")
    parser.add_argument('--scores', nargs='+', type=float, required=True, help="List of scores.")
    parser.add_argument('--logos', nargs='+', help="List of paths to logo images.")
    
    # --- Plot Specifications ---
    parser.add_argument('--title', type=str, default="ALM performance", help="Plot title.")
    parser.add_argument('--xlabel', type=str, default="Parameter count (billions)", help="X-axis label.")
    parser.add_argument('--ylabel', type=str, default="MMAU avg. test score", help="Y-axis label.")
    parser.add_argument('--highlight', type=str, default="Mellow", help="Specific model name to bold in the chart.")
    
    # --- Formatting & Sizing ---
    parser.add_argument('--width', type=float, default=10.0, help="Figure width.")
    parser.add_argument('--height', type=float, default=6.0, help="Figure height.")
    parser.add_argument('--zoom', type=float, default=0.1, help="Zoom level for the logos.")
    parser.add_argument('--text-offset-x', type=float, default=0.3, help="X-axis offset for text labels next to logos.")
    parser.add_argument('--fontsize-title', type=int, default=20, help="Title font size.")
    parser.add_argument('--fontsize-axes', type=int, default=16, help="Axes label font size.")
    parser.add_argument('--fontsize-labels', type=int, default=14, help="Data label font size.")
    parser.add_argument('--no-grid', dest='grid', action='store_false', help="Pass this flag to disable the background grid.")
    
    # --- Output ---
    parser.add_argument('--output', type=str, help="File path to save the plot (e.g., 'chart.png'). Displays to screen if omitted.")

    args = parser.parse_args()
    create_plot(args)

if __name__ == "__main__":
    main()



