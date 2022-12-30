In this unit we will setup the Google colab environment, which is cloud-based notebook environment that can be used alternatively to complete the ACDC Notebook exercises.

## **Contents**

- [Clone acdc-notebooks Repository](#clone-acdc-notebooks)
- [Upload the acdc-notebooks folder on your own google drive account](#upload-the-acdc-notebooks-to-google-drive)
- [Start the google colab notebook environment in the web-browser](#start-the-google-colab-notebook-environment-in-the-web-browser)
- [Mount the data from google drive inside the colab environment](#mount-the-data-from-google-drive-inside-the-colab-environment )                   
- [Install the dependencies to run the acdc-notebooks](#install-the-dependencies-to-run-the-acdc-notebooks)
- [Clone and install Point pillars github repos](#clone-and-install-the-Point-pillars-github-repositories)
- [Adjust the paths to access the data from acdc-notebooks folder mounted on the drive](#adjust-the-paths-to-access-the-data-from-acdc-notebooks-folder-mounted-on-the-drive)
- [Start working on the exercise Notebook](#start-working-on-the-exercise)
- [Run and Save the notebook](#run-the-the-colab-file-and-save-the-copy-in-the-drive)

## Clone acdc-notebooks

Start a terminal on your Linux/MacOS system and navigate to a directory where you want to store the acdc-notebooks repository. If you have never used a Unix-Shell (terminal) before, we strongly suggest you to do an [online tutorial](https://ubuntu.com/tutorials/command-line-for-beginners#1-overview) before you start this course.

We suggest you to navigate to the directory ~/Documents which is located in you ~/home directory and clone the acdc-notebooks repository there with the following command

``git clone https://github.com/ika-rwth-aachen/acdc-notebooks.git``

Note that you can clone the repository to any directory on your machine you want. This might be 
~/Documents/acdc-notebooks or ~/acdc-notebooks or some other directory.


Navigate inside the acdc folder, where we are supposed to clone the repositories for the lanelet from the github as follows,
1. Go to acdc-notebooks/docker/
2. Run ./run.sh 
3. Make a directory,
   `mkdir -p lanelet2` 
4. Navigate inside it
   `cd /lanelet2`
5. Clone the lanelet repo and build it,

   `git clone https://github.com/fzi-forschungszentrum-informatik/Lanelet2 /lanelet2`

   `source /opt/ros/noetic/setup.sh`

   `catkin config --source-space /lanelet2 - 
    DPYTHON_EXECUTABLE=/usr/bin/python3`

6. Build it now
   `catkin build`

## Upload the acdc-notebooks to google drive
1. Open the web browser and sign into your gmail account.
2. Next to the profile picture, you would see the google apps options, click on that and choose the google drive, and navigate to the google drive or you can directly navigate to this link, [Google drive](https://drive.google.com/) 
3. Once you are in the google drive, click on the New (+) option and click on the Folder upload, now choose the acdc-notebooks folder on your system, and click upload. Once this folder upload has been completed, you can try setting up the google colab environment from the browser.

## Start the google colab notebook environment in the web-browser
Go to the following link to start the notebook environment [google colab link](https://colab.research.google.com/), and  click on the new notebook and it will open the new cloud based notebook in the browser.

## Mount the data from google drive inside the colab environment 
1. You can now mount the Google Drive locally in the colab environment.The example below shows how to mount your Google Drive on your runtime using an authorization code, and how to write and read files there. Once executed, you will be able to see the acdc-notebooks folder at https://drive.google.com/.

This only supports reading, writing, and moving files; to programmatically modify sharing settings or other metadata, use one of the other options below.

Note: When using the 'Mount Drive' button in the file browser, no authentication codes are necessary for notebooks that have only been edited by the current user.  
Try to open new code cell in the colab, and run following commands, 

```python
from google.colab import drive  
drive.mount('/content/drive')
```
 
## Install the dependencies to run the acdc-notebooks
1. Then navigate to the location inside the acdc-notebooks folder where requirements.txt file is located as follows

`!ls`

`!cd /MyDrive/acdc-notebooks/docker/`

2. Install the all the dependencies needed to run the notebooks

`!pip install -r requirements.txt`

## Clone and install the Point pillars github repositories

`!pip install git+https://github.com/ika-rwth-aachen/PointPillars.git@fix/ika-changes`

## Adjust the paths to access the data from acdc-notebooks folder mounted on the drive
Then edit the paths for the datasets stored in the google drive and colab filesystem as follows,

```python
DATA_ROOT = "/content/drive/MyDrive/datasets/.."
MODEL_ROOT = "/content/.."
```

## Start working on the exercise

1. open the google colab and upload the given notebook or navigate to that folder in drive and launch that notebook by right clicking on it and click open with >> google colabaratory

Note: Then comment out functions to plot the data using functions setUpPlot, plot2DVertices, plot2DLabel, plot2DBox error as they are not supported in the colab.

## Run the the colab file and save the copy in the drive
1. You can setup the runtime and use GPU to run your code, 
Runtime >> Change Runtime type >> choose from the dropdown >> save
2. you can run each cell by clicking the radio button next to the cell
3. once you are done using the notebook, try to save it in the drive so that you could use it again.

In case, you have any difficulty setting up the environment, do let us know here with the detailed description of your error.

Thanks you!