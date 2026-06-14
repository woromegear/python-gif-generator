# create_gif.py
import imageio.v3 as iio

# 1. List the filenames of the images you want to combine
filenames = ['team-pic1.png', 'team-pic2.png']

# 2. Create an empty list to store the raw image data
images = []

# 3. Loop through the files, read their pixel data, and add them to our list
for filename in filenames:
    images.append(iio.imread(filename))

# 4. Compile the images list into an animated GIF
iio.imwrite('team.gif', images, duration=500, loop=0)

print("🎉 Your GIF has been successfully created as 'team.gif'!")