import glfw
from OpenGL.GL import *
import numpy as np

def render():
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIndentity()


def main():
    if not glfw.init():
         return
    # Create a windowed mode window and its OpenGL context
    window = glfw.create_window(480,480,"2021039861-2-2", None,None)
    if not window:
        glfw.terminate()
        return
    # Make the window's context current
    glfw.make_context_current(window)
    # Loop until the user closes the window
    while not glfw.window_should_close(window):
        # Poll events
        glfw.poll_events()
        # Render here, e.g. using pyOpenGL
        render()
        # Swap front and back buffers
        glfw.swap_buffers(window)
    glfw.terminate()

if __name__ == "__main__":
        main()

