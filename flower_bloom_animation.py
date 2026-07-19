import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Circle, Ellipse, Polygon
import matplotlib.patches as mpatches

def create_flower_bloom_animation(output_file='flower_bloom.mp4', duration=10, fps=30):
    """
    Create a 10-second animation of a white flower blooming from bud to full bloom.
    
    Args:
        output_file: Output video file name
        duration: Duration of animation in seconds
        fps: Frames per second
    """
    
    total_frames = duration * fps
    
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(10, 10), facecolor='#2d5016')
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Create stem and leaves
    def draw_stem_and_leaves(ax):
        # Main stem
        ax.plot([0, 0], [-4.5, 0], color='#2d5016', linewidth=8, zorder=1)
        
        # Left leaf
        leaf_left = Ellipse((-1.2, -2), 0.8, 2.5, angle=45, 
                            facecolor='#3d7018', edgecolor='#2d5016', linewidth=1, zorder=2)
        ax.add_patch(leaf_left)
        
        # Right leaf
        leaf_right = Ellipse((1.2, -2.5), 0.8, 2.5, angle=-45, 
                             facecolor='#3d7018', edgecolor='#2d5016', linewidth=1, zorder=2)
        ax.add_patch(leaf_right)
    
    draw_stem_and_leaves(ax)
    
    # Initialize containers for flower parts
    petals = []
    center_circle = None
    
    def create_petal(angle, bloom_progress):
        """Create a single petal based on bloom progress"""
        # Petal parameters
        petal_length = 1.5 * bloom_progress
        petal_width = 0.6 * bloom_progress
        
        # Petal position (radiates from center)
        x = petal_length * 0.7 * np.cos(np.radians(angle))
        y = petal_length * 0.7 * np.sin(np.radians(angle))
        
        # Create ellipse for petal
        petal = Ellipse((x, y), petal_width, petal_length, angle=angle,
                       facecolor='white', edgecolor='#f0f0f0', linewidth=1.5, 
                       alpha=0.95, zorder=3)
        return petal
    
    def update_frame(frame):
        nonlocal petals, center_circle
        
        # Calculate bloom progress (0 to 1)
        bloom_progress = frame / total_frames
        
        # Clear previous petals
        for petal in petals:
            petal.remove()
        petals.clear()
        
        # Remove previous center
        if center_circle is not None:
            center_circle.remove()
        
        # Create petals in a circular pattern
        num_petals = int(8 * bloom_progress)  # Gradually add more petals
        if num_petals < 1:
            num_petals = 1
        
        petal_angles = np.linspace(0, 360, num_petals, endpoint=False)
        
        for angle in petal_angles:
            petal = create_petal(angle, bloom_progress)
            ax.add_patch(petal)
            petals.append(petal)
        
        # Create center (yellow stamen)
        center_size = 0.4 + 0.3 * bloom_progress
        center_circle = Circle((0, 0), center_size, 
                              facecolor='#FFD700', edgecolor='#FFA500', 
                              linewidth=1, zorder=4, alpha=0.9)
        ax.add_patch(center_circle)
        
        # Add title with progress
        ax.set_title('White Flower Blooming', fontsize=20, color='white', 
                    fontweight='bold', pad=20)
        
        return petals + [center_circle]
    
    # Create animation
    anim = animation.FuncAnimation(fig, update_frame, frames=total_frames,
                                   interval=1000/fps, blit=True, repeat=False)
    
    # Save animation
    print(f"Generating {output_file}...")
    Writer = animation.writers['ffmpeg']
    writer = Writer(fps=fps, bitrate=2000)
    anim.save(output_file, writer=writer, dpi=100)
    print(f"Animation saved as {output_file}")
    
    plt.close()

if __name__ == '__main__':
    create_flower_bloom_animation('flower_bloom.mp4', duration=10, fps=30)
