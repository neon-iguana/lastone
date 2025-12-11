from byuimage import Image
import sys


def validate_commands(args):
    flags = ["-d","-k","-s","-g","-b","-f","-m","-c","-y"]
    if args[1] in flags and len(args) >= 3:
        print("valid")
        return True
    else:
        print("invalid")


def make_borders(filename, weight,r,g,b):
    inpimage = Image(filename)
    nimage = Image.blank((inpimage.width + (weight * 2)),(inpimage.height + (weight * 2)))
    for y in range(nimage.height):
        for x in range(nimage.width):
            if x <= weight or x >= (weight + inpimage.width):
                pixel = nimage.get_pixel(x,y)
                pixel.red = r
                pixel.green = g
                pixel.blue = b
            if y <= weight or y >= (weight + inpimage.height):
                pixel = nimage.get_pixel(x,y)
                pixel.red = r
                pixel.green = g
                pixel.blue = b
    for y in range(inpimage.height):
        for x in range(inpimage.width):
                inpixel = inpimage.get_pixel(x,y)
                inpixelr = inpixel.red
                inpixelg = inpixel.green
                inpixelb = inpixel.blue
                pixel = nimage.get_pixel((x + weight),(y + weight))
                pixel.red = inpixelr
                pixel.green = inpixelg
                pixel.blue = inpixelb
    return nimage


def imagerange(inpimage,nimage,xfactor,yfactor,weight):
    #places an image at a specified location by the factor for the collage.
    lxbound = (xfactor * weight) + ((xfactor - 1) * inpimage.width)
    rxbound = xfactor * (weight + inpimage.width)
    lybound = (yfactor * weight) + ((yfactor - 1) * inpimage.height)
    rybound = yfactor * (weight + inpimage.height)
    for y in range(nimage.height):
        for x in range(nimage.width):
            if x in range(lxbound,rxbound):
                if y in range(lybound,rybound):
                    pixel = nimage.get_pixel(x,y)
                    im1pixel = inpimage.get_pixel(x-lxbound,y-lybound)
                    inpr = im1pixel.red
                    inpg = im1pixel.green
                    inpb = im1pixel.blue
                    pixel.red = inpr
                    pixel.green = inpg
                    pixel.blue = inpb

""""
awesomely horrifying attempt1 that took wayyyy too much time and is why the assignment is late
def collage(f1,f2,f3,f4, weight):
    weight = int(weight)
    image1 = Image(f1)
    image2 = Image(f2)
    image3 = Image(f3)
    image4 = Image(f4)
    imwidth = (image1.width * 2) + (3 * weight)
    imheight = (image1.height * 2) + (3 * weight)
    nimage = Image.blank(imwidth,imheight)
    for pixel in nimage:
        pixel.red = 0
        pixel.green = 0
        pixel.blue = 0
    for y in range(nimage.height):
        for x in range(nimage.width):
            if weight < x < (weight + image1.width):
                if weight < y < (weight + image1.height):
                    pixel = nimage.get_pixel(x,y)
                    im1pixel = image1.get_pixel(x-weight,y-weight)
                    inpr = im1pixel.red
                    inpg = im1pixel.green
                    inpb = im1pixel.blue
                    pixel.red = inpr
                    pixel.green = inpg
                    pixel.blue = inpb
    for y in range(nimage.height):
        for x in range(nimage.width):
            if ((2 * weight) + image1.width) < x < (2 * (image1.width + weight)):
                if weight < y < (weight + image1.height):
                    pixel = nimage.get_pixel(x,y)
                    im2pixel = image2.get_pixel( x -((2 * weight) + image1.width), y-weight)
                    inpr = im2pixel.red
                    inpg = im2pixel.green
                    inpb = im2pixel.blue
                    pixel.red = inpr
                    pixel.green = inpg
                    pixel.blue = inpb
    for y in range(nimage.height):
        for x in range(nimage.width):
            if weight < x < (weight + image1.width):
                if ((2 * weight) + image1.height) < y < ((2 * weight) + (2 * image1.height)):
                    pixel = nimage.get_pixel(x,y)
                    im3pixel = image3.get_pixel(x-weight, y -((2 * weight) + image1.height))
                    inpr = im3pixel.red
                    inpg = im3pixel.green
                    inpb = im3pixel.blue
                    pixel.red = inpr
                    pixel.green = inpg
                    pixel.blue = inpb
    for y in range(nimage.height):
        for x in range(nimage.width):
            if ((2 * weight) + image1.width) < x < ((2 * weight) + (2 * image1.width)):
                if ((2 * weight) + image1.height) < y < ((2 * weight) + (2 * image1.height)):
                    pixel = nimage.get_pixel(x,y)
                    im4pixel = image4.get_pixel(x - ((2 * weight) + image1.width), y -((2 * weight) + image1.height))
                    inpr = im4pixel.red
                    inpg = im4pixel.green
                    inpb = im4pixel.blue
                    pixel.red = inpr
                    pixel.green = inpg
                    pixel.blue = inpb
    nimage.show()
    return nimage
"""

def collage(f1,f2,f3,f4, weight):
    weight = int(weight)
    image1 = Image(f1)
    image2 = Image(f2)
    image3 = Image(f3)
    image4 = Image(f4)
    imwidth = (image1.width * 2) + (3 * weight)
    imheight = (image1.height * 2) + (3 * weight)
    nimage = Image.blank(imwidth,imheight)
    for pixel in nimage:
        pixel.red = 0
        pixel.green = 0
        pixel.blue = 0
    imagerange(image1,nimage,1,1,weight)
    imagerange(image2,nimage,2,1,weight)
    imagerange(image3,nimage,1,2,weight)
    imagerange(image4,nimage,2,2,weight)
    nimage.show()
    return nimage


def detect_green(pixel,factor,threshold):
    factor = float(factor)
    threshold = float(threshold)
    average = (pixel.red + pixel.green + pixel.blue) / 3
    if pixel.green >= factor * average and pixel.green >  threshold:
        return True
    else:
        return False


def greescreen(fimage,bimage,threshold,factor):
    fimage = Image(fimage)
    bimage = Image(bimage)
    for y in range(fimage.height):
        for x in range(fimage.width):
            bixel = bimage.get_pixel(x,y)
            fixel = fimage.get_pixel(x,y)
            if detect_green(fixel,factor,threshold):
                fixel.red = bixel.red
                fixel.green = bixel.green
                fixel.blue = bixel.blue
    fimage.show()
    return fimage


def display(imgfile):
    image = Image(imgfile)
    image.show()


def darken(filename, percent):
    percent = float(percent)
    image = Image(filename)
    for y in range(image.height):
        for x in range(image.width):
            pixel = image.get_pixel(x,y)
            pixel.red = pixel.red * (1-percent)
            pixel.blue = pixel.blue * (1-percent)
            pixel.green = pixel.green * (1-percent)
    return image


def flipped(filename):
    image = Image(filename)
    nimage = Image.blank(image.width,image.height)
    for y in range(nimage.height):
        for x in range(nimage.width):
            pixel = image.get_pixel(x,y)
            orgred = pixel.red
            orgblue = pixel.blue
            orgreen = pixel.green
            nixel = nimage.get_pixel(x,(image.height - y - 1))
            nixel.red = orgred
            nixel.blue = orgblue
            nixel.green = orgreen
    return nimage


def mirror(filename):
    image = Image(filename)
    nimage = Image.blank(image.width,image.height)
    for y in range(nimage.height):
        for x in range(nimage.width):
            pixel = image.get_pixel(x,y)
            orgred = pixel.red
            orgblue = pixel.blue
            orgreen = pixel.green
            nixel = nimage.get_pixel((image.width - x - 1),y)
            nixel.red = orgred
            nixel.blue = orgblue
            nixel.green = orgreen
    return nimage


def grayscale(filename):
    image = Image(filename)
    for y in range(image.height):
        for x in range(image.width):
            pixel = image.get_pixel(x,y)
            average = (pixel.red + pixel.green + pixel.blue) / 3
            pixel.red = average
            pixel.blue = average
            pixel.green = average
    return image


def sepia(filename):
    image = Image(filename)
    for y in range(image.height):
        for x in range(image.width):
            pixel = image.get_pixel(x,y)
            tred = 0.393*pixel.red + 0.769*pixel.green + 0.189*pixel.blue
            treen = 0.349*pixel.red + 0.686*pixel.green + 0.168*pixel.blue
            trube = 0.272*pixel.red + 0.534*pixel.green + 0.131*pixel.blue
            pixel.red = tred
            pixel.green = treen
            pixel.blue = trube
            if pixel.red > 255:
                pixel.red = 255
            if pixel.blue > 255:
                pixel.blue = 255
            if pixel.green > 255:
                pixel.green = 255
    return image


def main(args):
    if validate_commands(args):
        if args[1] == "-d":
            display(args[2])
        if args[1] == "-k":
            darkimage = darken(args[2],args[4])
            darkimage.save(args[3])
        if args[1] == "-s":
            sepimage = sepia(args[2])
            sepimage.save(args[3])
        if args[1] == "-g":
            grimage = grayscale(args[2])
            grimage.save(args[3])
        if args[1] == "-b":
            bordimage = make_borders(args[2],int(args[4]),int(args[5]),int(args[6]),int(args[7]))
            bordimage.save(args[3])
        if args[1] == "-f":
            flimage = flipped(args[2])
            flimage.save(args[3])
        if args[1] == "-m":
            flimage = mirror(args[2])
            flimage.save(args[3])
        if args[1] == "-c":
            climage = collage(args[2],args[3],args[4],args[5],args[7])
            climage.save(args[6])
        if args[1] == "-y":
            greenmage = greescreen(args[2],args[3],args[5],args[6])
            greenmage.save(args[4])


if __name__ == "__main__":
    main(sys.argv)