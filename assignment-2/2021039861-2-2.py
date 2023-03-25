import glfw
from OpenGL.GL import *
import numpy as np

types = [GL_POLYGON, GL_POINTS, GL_LINES, GL_LINE_STRIP, GL_LINE_LOOP, GL_TRIANGLES, GL_TRIANGLE_STRIP, GL_TRIANGLE_FAN, GL_QUADS, GL_QUAD_STRIP]

def render(num):
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()
    glBegin(types[num])
    glColor3ub(255,255,255)
    angle = np.linspace(0, np.pi * 2, 13)
    for i in angle:
        glVertex2f(np.cos(i), np.sin(i)) 
    glEnd()

def key_callback(window, key, scancode, action, mods):
    global num
    if key == glfw.KEY_1:
        num = 1
    elif key == glfw.KEY_2:
        num = 2
    elif key == glfw.KEY_3:
        num = 3
    elif key == glfw.KEY_4:
        num = 4
    elif key == glfw.KEY_5:
        num = 5
    elif key == glfw.KEY_6:
        num = 6
    elif key == glfw.KEY_7:
        num = 7
    elif key == glfw.KEY_8:
        num = 8
    elif key == glfw.KEY_9:
        num = 9
    elif key == glfw.KEY_0:
        num = 0




def main():
    if not glfw.init():
         return
    # Create a windowed mode window and its OpenGL context
    window = glfw.create_window(480,480,"2021039861-2-2", None,None)
    if not window:
        glfw.terminate()
        return

    glfw.set_key_callback(window, key_callback)

    # Make the window's context current
    glfw.make_context_current(window)
    
    global num
    num = 3
    # Loop until the user closes the window
    while not glfw.window_should_close(window):
        # Poll events
        glfw.poll_events()
        # Render here, e.g. using pyOpenGL
        render(num)
        # Swap front and back buffers
        glfw.swap_buffers(window)
    glfw.terminate()

if __name__ == "__main__":
    main()

