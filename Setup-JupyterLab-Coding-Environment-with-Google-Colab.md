In this unit we will setup the Google colab environment, which is cloud-based notebook environment that can be used alternatively to complete the ACDC Notebook exercises.

##Contents

- [Clone acdc-notebooks Repository](https://github.com/ika-rwth-aachen/acdc/wiki/Setup-JupyterLab-Coding-Environment#clone-acdc-notebooks-repository)
- [Upload the acdc-notebooks folder on your own google drive account]()
- [Start the google colab notebook environment in the web-browser](https://colab.research.google.com/)
- [Mount the data from google drive inside the colab environment](https://colab.research.google.com/notebooks/io.ipynb)                   
- [Install the dependencies to run the acdc-notebooks]()
- [Clone and build the Lanelets and Point pillars github repos]()
- [Adjust the paths to access the data from acdc-notebooks folder mounted on the drive]()
- [Start working on excercise]()

## Clone acdc-notebooks Repository

Start a terminal on your Linux/MacOS system and navigate to a directory where you want to store the acdc-notebooks repository. If you have never used a Unix-Shell (terminal) before, we strongly suggest you to do an [online tutorial](https://ubuntu.com/tutorials/command-line-for-beginners#1-overview) before you start this course.

We suggest you to navigate to the directory ~/Documents which is located in you ~/home directory and clone the acdc-notebooks repository there with the following command

git clone https://github.com/ika-rwth-aachen/acdc-notebooks.git

    Note that you can clone the repository to any directory on your machine you want. This might be ~/Documents/acdc-notebooks or ~/acdc-notebooks or some other directory.

After cloning, your local acdc-notebooks directory should have the same contents like you can see in the following:


## Upload the acdc-notebooks folder on your own google drive account
## Start the google colab notebook environment in the web-browser
## Mount the data from google drive inside the colab environment                  
## Install the dependencies to run the acdc-notebooks
## Clone and build the Lanelets and Point pillars github repositories
## Adjust the paths to access the data from acdc-notebooks folder mounted on the drive
## Start working on excercise

1. open the google colab and upload the given notebook.
2. in the beginning of notebook, we need to add a few cells to install the dependencies to run our code.
3. Download the requirment.txt file from acdc-notebooks/docker folder, and upload it to the colab filesystem
and run it,
!pip install -r requirements.txt
4. then add second cell, where we are supposed to clone the repositories for the lanelet from the github,
!git clone https://github.com/fzi-forschungszentrum-informatik/Lanelet2 /lanelet2 && \
!cd /lanelet2 && \
!source /opt/ros/noetic/setup.sh && \
!catkin config --source-space /lanelet2 -DPYTHON_EXECUTABLE=/usr/bin/python3 && \
!catkin build
5. add another cell and clone the point pillars git repo
!pip install git+https://github.com/ika-rwth-aachen/PointPillars.git@fix/ika-changes

6.Mounting Google Drive locally

The example below shows how to mount your Google Drive on your runtime using an authorization code, and how to write and read files there. Once executed, you will be able to see the new file (foo.txt) at https://drive.google.com/.

This only supports reading, writing, and moving files; to programmatically modify sharing settings or other metadata, use one of the other options below.

Note: When using the 'Mount Drive' button in the file browser, no authentication codes are necessary for notebooks that have only been edited by the current user.

7.then we should add all the auxillary files to the colab file system and import necessary functions inside the google colab file

8. Then edit the paths for the datasets stored in the google drive and colab filesystem as follows,
DATA_ROOT = "/content/drive/MyDrive/datasets/kitti"
MODEL_ROOT = "/content/sample_data/model/validation" 

9. Then comment out functions to plot the data using functions setUpPlot, plot2DVertices, plot2DLabel, plot2DBox error

10. Run the the colab file and save the copy in the drive.


## Instruction 2