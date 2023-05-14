#!/usr/bin/env python3
# -*- coding: utf-8 -*
# sample_python aims to allow seamless integration with lua.
# see examples below

import os
import sys
import pdb  # use pdb.set_trace() for debugging
import code # or use code.interact(local=dict(globals(), **locals()))  for debugging.
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image 
class Color:
    def __init__(self, R, G, B):
        self.color=np.array([R,G,B]).astype(np.float)

    # Gamma corrects this color.
    # @param gamma the gamma value to use (2.2 is generally used).
    def gammaCorrect(self, gamma):
        inverseGamma = 1.0 / gamma;
        self.color=np.power(self.color, inverseGamma)

    def toUINT8(self):
        return (np.clip(self.color, 0,1)*255).astype(np.uint8)

class Sphere:
    def __init__(self, radius, center, shader):
        self.radius = radius
        self.center = center
        self.shader = shader

class Shader:
    def __init__(self,name):
        self.name = name

class Lambertian(Shader):
    def __init__(self, name, diffuseColor):
        super().__init__(name)
        self.diffuseColor = diffuseColor

class Phong(Shader):
    def __init__(self, name, diffuseColor, specularColor, exponent):
        super().__init__(name)
        self.diffuseColor = diffuseColor
        self.specularColor = specularColor
        self.exponent = exponent

def raytracing(lists, ray, viewPoint):
    idx = -1
    num = 0
    m = sys.maxsize

    for i in lists:
        x = np.sum(ray * ray)
        y = np.sum((viewPoint - i.center)*ray)
        z = np.sum((viewPoint - i.center)**2) - i.radius**2

        if y**2 - x * z >= 0:
            if -y + np.sqrt(y**2 - x * z) >= 0:
                if m >= (-y + np.sqrt(y**2 - x * z)) / x:
                    m = (-y + np.sqrt(y**2 - x * z)) / x
                    idx = num

            if -y - np.sqrt(y**2 - x * z) >= 0:
                if m >= (-y - np.sqrt(y**2 - x * z)) / x:
                    m = (-y - np.sqrt(y**2 - x * z)) / x
                    idx = num

        num = num + 1

    return [m, idx]

def shading(m, ray, viewPoint, lists, idx, light):
    suf = lists[idx]
    n = np.array([0,0,0])
    v = -m * ray

    n = viewPoint + m * ray - suf.center

    n = n / np.sqrt(np.sum(n * n))

    r = 0
    g = 0
    b = 0

    for i in light:
        light_i = v + i[0] - viewPoint
        light_i = light_i / np.sqrt(np.sum(light_i * light_i))

    checking = raytracing(lists, -light_i, i[0])

    if checking[1] == idx:
        if lists[idx].shader.__class__.__name__ == 'Lambertian':
            r = r + suf.shader.diffuseColor[0] * i[1][0] * max(0, np.dot(light_i, n))
            g = g + suf.shader.diffuseColor[1] * i[1][1] * max(0, np.dot(light_i, n))
            b = b + suf.shader.diffuseColor[2] * i[1][2] * max(0, np.dot(light_i, n))
        
        elif lists[idx].shader.__class__.__name__ == 'Phong':
            v_unit = v / np.sqrt(np.sum(v*v))
            h = v_unit + light_i
            h = h / np.sqrt(np.sum(h*h))
            r = r + suf.shader.diffuseColor[0] * i[1][0] * max(0, np.dot(light_i,n)) + suf.shader.specularColor[0] * i[1][0] * pow(max(0, np.dot(n, h)), suf.shader.exponent[0])
            g = g + suf.shader.diffuseColor[1] * i[1][1] * max(0, np.dot(light_i,n)) + suf.shader.specularColor[1] * i[1][1] * pow(max(0, np.dot(n, h)), suf.shader.exponent[0])
            b = b + suf.shader.diffuseColor[2] * i[1][2] * max(0, np.dot(light_i,n)) + suf.shader.specularColor[2] * i[1][2] * pow(max(0, np.dot(n, h)), suf.shader.exponent[0])

    result = Color(r,g,b)
    result.gammaCorrect(2.2)
    return result.toUINT8()

def main():

    tree = ET.parse(sys.argv[1])
    root = tree.getroot()

    sphereList = []
    lightList = []
    viewPoint = np.array([0,0,0]).astype(np.float)
    # set default values
    viewDir=np.array([0,0,-1]).astype(np.float)
    viewUp=np.array([0,1,0]).astype(np.float)
    viewProjNormal=-1*viewDir  # you can safely assume this. (no examples will use shifted perspective camera)
    viewWidth=1.0
    viewHeight=1.0
    projDistance=1.0
    intensity=np.array([1,1,1]).astype(np.float)  # how bright the light is.
    print(np.cross(viewDir, viewUp))
    specularColor =[]
    exponent = []
    shaderList = []
    count_num = 0

    imgSize=np.array(root.findtext('image').split()).astype(np.int)
    for c in root.findall('camera'):
        viewPoint=np.array(c.findtext('viewPoint').split()).astype(np.float)
        print('viewpoint', viewPoint)
        viewDir = np.array(c.findtext('viewDir').split()).astype(np.float)
        viewUp = np.array(c.findtext('viewUp').split()).astype(np.float)
        viewDir = np.array(c.findtext('viewDir').split()).astype(np.float)
        projNormal = np.array(c.findtext('projNormal').split()).astype(np.float)
    
        projDistance = c.findtext('projDistance')

        projDistance = float(projDistance) if projDistance else 1.0
        viewWidth = np.array(c.findtext('viewWidth').split()).astype(np.float)
        viewHeight = np.array(c.findtext('viewHeight').split()).astype(np.float)

    for c in root.findall('shader'):
        diffuseColor_c=np.array(c.findtext('diffuseColor').split()).astype(np.float)
        print('name', c.get('name'))
        print('diffuseColor', diffuseColor_c)
        name_ = c.get('name')

        if(c.get('type') == "Lambertian"):
            shader = Lambertian(name_, diffuseColor_c)
            shaderList.append(shader)
        else:
            specularColor = np.array(c.findtext('specularColor').split()).astype(np.float)
            exponent = np.array(c.findtext('exponent').split()).astype(np.float)
            shader = Phong(name_, diffuseColor_c, specularColor, exponent)
            shaderList.append(shader)

    for c in root.findall('surface'):
        center = np.array(c.findtext('center').split()).astype(np.float)
        radius = np.array(c.findtext('radius').split()).astype(np.float)
        shader = shaderList[count_num]

        sphereList.append(Sphere(radius, center, shader))
        count_num = count_num + 1

    for c in root.findall('light'):
        lightPosition = np.array(c.findtext('position').split()).astype(np.float)
        lightIntensity = np.array(c.findtext('intensity').split()).astype(np.float)
        lightList.append((lightPosition, lightIntensity))
    #code.interact(local=dict(globals(), **locals()))  

    # Create an empty image
    channels=3
    img = np.zeros((imgSize[1], imgSize[0], channels), dtype=np.uint8)
    img[:,:]=0
    
    width = viewWidth / imgSize[0]
    height = viewHeight / imgSize[1]

    w = viewDir
    u = np.cross(w, viewUp)
    v = np.cross(w, u)

    w_unit = w / np.sqrt(np.sum(w * w))
    u_unit = u / np.sqrt(np.sum(u * u))
    v_unit = v / np.sqrt(np.sum(v * v))

    s = w_unit * projDistance - u_unit * width * (imgSize[0]/2 + 1/2) - v_unit * height * (imgSize[1]/2 + 1/2)

    for x in np.arange(imgSize[0]):
        for y in np.arange(imgSize[1]):
            ray = s + u_unit * x * width + v_unit * y * height
            a1 = raytracing(sphereList, ray, viewPoint)
            img[y][x] = shading(a1[0], ray, viewPoint, sphereList, a1[1], lightList)
            
    # replace the code block below!

    rawimg = Image.fromarray(img, 'RGB')
    #rawimg.save('out.png')
    rawimg.save(sys.argv[1]+'.png')
    
if __name__=="__main__":
    main()
