#!/usr/bin/env python3
import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser(
        description="Convert an STL file to a rotating GIF animation using PyVista.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument("input_stl", help="Path to the input STL file.")
    parser.add_argument("-o", "--output", help="Path to the output GIF file. If not provided, it will use the input filename with a .gif extension.")
    parser.add_argument("--color", default="lightblue", help="Color of the mesh.")
    parser.add_argument("--background", default="white", help="Background color.")
    parser.add_argument("--frames", type=int, default=36, help="Number of frames for the animation.")
    parser.add_argument("--view", default="isometric", choices=["isometric", "xy", "xz", "yz"], help="Initial view orientation.")
    parser.add_argument("--rot-azimuth", type=float, default=360.0, help="Total degrees to rotate around the vertical axis.")
    parser.add_argument("--rot-elevation", type=float, default=0.0, help="Total degrees to rotate around the horizontal axis.")
    parser.add_argument("--rot-roll", type=float, default=0.0, help="Total degrees to roll the camera.")
    parser.add_argument("--resolution", default="800,600", help="Resolution of the GIF in 'width,height' format.")
    parser.add_argument("--fps", type=float, default=10.0, help="Frames per second for the animation.")
    parser.add_argument("--palettesize", type=int, default=256, help="Number of colors for the GIF palette (2-256).")
    parser.add_argument("--no-subrectangles", action="store_true", help="Disable subrectangle optimization (increases file size).")

    # Show help if no arguments are provided
    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)

    args = parser.parse_args()

    input_path = args.input_stl
    if not os.path.isfile(input_path):
        print(f"Error: Input file '{input_path}' not found.", file=sys.stderr)
        sys.exit(1)

    output_path = args.output
    if output_path is None:
        base_name = os.path.splitext(input_path)[0]
        output_path = f"{base_name}.gif"

    try:
        width, height = map(int, args.resolution.split(','))
        window_size = [width, height]
    except ValueError:
        print("Error: Resolution must be in 'width,height' format (e.g., '800,600').", file=sys.stderr)
        sys.exit(1)

    try:
        import pyvista as pv
    except ImportError:
        print("Error: pyvista is not installed. Please install dependencies using 'pip install -r requirements.txt'.", file=sys.stderr)
        sys.exit(1)
        
    try:
        import imageio
    except ImportError:
        print("Error: imageio is not installed, which is required for GIF export. Please install dependencies using 'pip install -r requirements.txt'.", file=sys.stderr)
        sys.exit(1)

    print(f"Loading '{input_path}'...")
    try:
        mesh = pv.read(input_path)
    except Exception as e:
        print(f"Error reading STL file: {e}", file=sys.stderr)
        sys.exit(1)

    print("Setting up rendering...")
    plotter = pv.Plotter(off_screen=True, window_size=window_size)
    plotter.add_mesh(mesh, color=args.color, smooth_shading=True)
    plotter.set_background(args.background)

    # Set initial view
    if args.view == "isometric":
        plotter.view_isometric()
    elif args.view == "xy":
        plotter.view_xy()
    elif args.view == "xz":
        plotter.view_xz()
    elif args.view == "yz":
        plotter.view_yz()

    print(f"Exporting GIF to '{output_path}'...")
    try:
        plotter.open_gif(
            output_path, 
            fps=args.fps, 
            palettesize=args.palettesize, 
            subrectangles=not args.no_subrectangles
        )
        
        # Calculate rotation per frame
        az_step = args.rot_azimuth / args.frames
        el_step = args.rot_elevation / args.frames
        roll_step = args.rot_roll / args.frames

        for i in range(args.frames):
            plotter.write_frame()
            if az_step != 0:
                plotter.camera.azimuth += az_step
            if el_step != 0:
                plotter.camera.elevation += el_step
            if roll_step != 0:
                plotter.camera.roll += roll_step
            print(f"  Frame {i+1}/{args.frames} rendered.", end='\r')
            
        plotter.close()
        print(f"\nSuccessfully created '{output_path}'")
    except Exception as e:
        print(f"\nError creating GIF: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
