imageRGB = None

COLOR_RGB2HSV = None

def cvtColor():

    pass

def applyClaheValue():

    pass

def adaptiveMedianFilter():

    pass

def otsuThreshold():

    pass

def morphFilterAndReconstruct():

    pass

def houghTransform():

    pass

def buildingRemoval():

    pass

def applyClaheHueAndSaturation():

    pass

def compareRoutes():

    pass

imageHSV = cvtColor(imageRGB, COLOR_RGB2HSV)

# Route A

claheImage = applyClaheValue(imageHSV)

smoothedImage = adaptiveMedianFilter(claheImage)

binaryImage = otsuThreshold(smoothedImage)

filteredImage = morphFilterAndReconstruct(binaryImage)

houghTransformImage = houghTransform(filteredImage)

buildingRemovedImage = buildingRemoval(filteredImage)

predictionRouteA = houghTransformImage | buildingRemovedImage

# Route B

claheImage = applyClaheHueAndSaturation(imageHSV)

smoothedImage = adaptiveMedianFilter(claheImage)

binaryImage = otsuThreshold(smoothedImage)

predictionRouteB = morphFilterAndReconstruct(binaryImage)

compareRoutes(predictionRouteA, predictionRouteB)