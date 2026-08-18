#Q) install a external module and pefrom the opreation

import pyttsx3

# Initialize the speech engine
engine = pyttsx3.init()

# Set optional properties (rate and volume)
engine.setProperty('rate', 150)  # Words per minute
engine.setProperty('volume', 0.9) # Volume between 0.0 and 1.0

# Define the text to be spoken
text = " santhosh lanja  ."

# Add text to the speech queue and play it
engine.say(text)
engine.runAndWait()   