# STL to GIF Converter

A command-line utility to convert 3D STL files into smoothly rotating GIF animations. It uses [PyVista](https://docs.pyvista.org/) for rendering and includes several built-in optimizations to produce high-quality, lightweight GIFs.

## Features

- **Seamless Looping:** The animation engine calculates perfectly smooth loop intervals.
- **Smart Optimization:** By default, it uses subrectangle optimization, meaning only the pixels that change between frames are saved, drastically reducing the final file size.
- **Customizable Looks:** Control the object color, background color, resolution, and frame rate.
- **Adjustable Rotations:** Tweak rotation amounts on the azimuth, elevation, and roll axes.

## Installation

This tool requires Python 3. To install the tool and its dependencies globally on your system (or in a virtual environment), simply run:

```bash
pip install .
```

*(This will automatically install `pyvista` and `imageio` and register the `stl_to_gif` command).*

## Usage

```bash
stl_to_gif <input_stl> [options]
```

### Positional Arguments:
- `input_stl` : Path to the input STL file.

### Basic Options:
- `-o, --output` : Path to the output GIF file. If not provided, it will use the input filename with a `.gif` extension.
- `--color` : Color of the 3D mesh (default: `lightblue`).
- `--background` : Background color of the animation (default: `white`).
- `--view` : Initial view orientation. Options are `isometric`, `xy`, `xz`, `yz` (default: `isometric`).

### Animation Options:
- `--frames` : Number of frames for the animation (default: `36`).
- `--fps` : Frames per second for the GIF playback (default: `10.0`).
- `--rot-azimuth` : Total degrees to rotate around the vertical axis (default: `360.0`).
- `--rot-elevation` : Total degrees to rotate around the horizontal axis (default: `0.0`).
- `--rot-roll` : Total degrees to roll the camera (default: `0.0`).

### Quality & File Size Options:
- `--resolution` : Resolution of the GIF in 'width,height' format (default: `800,600`).
- `--palettesize` : Number of colors for the GIF palette, from 2 to 256 (default: `256`).
- `--no-subrectangles` : Disable subrectangle optimization. Disabling this will greatly increase the file size.

## Examples

**1. Basic Conversion:**
Convert `model.stl` into `model.gif` with default settings (360° rotation over 36 frames).
```bash
stl_to_gif model.stl
```

**2. Custom Colors and Resolution:**
Create a red model on a black background at a smaller resolution (400x300) for a tighter file size.
```bash
stl_to_gif model.stl --color red --background black --resolution 400,300
```

**3. Adjusting the Animation Speed:**
Create an ultra-smooth 60-frame animation playing at 30 frames per second.
```bash
stl_to_gif model.stl --frames 60 --fps 30
```

**4. Changing the Rotation Axis:**
Tumble the model forward 180 degrees over the horizontal axis instead of spinning around the vertical axis.
```bash
stl_to_gif model.stl --rot-azimuth 0 --rot-elevation 180
```
