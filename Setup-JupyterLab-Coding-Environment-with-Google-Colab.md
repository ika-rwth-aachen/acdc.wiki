## Contents
- [Instruction 1](#instruction-1)
- [Instruction 2](#instruction-2)
I will write the detailed desrciption tomorrow
## Instruction 1
In case, you are not able to run tutorial in the jupyter notebook, you can try to run the tutorial in the google colab.
to run the tutorial, first of all, we need to set up the environment and to do that steps are as follows,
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

6.the open the google drive and upload the data in folder , and mount it inside the colab file as follows 
from google.colab import drive
drive.mount('/content/drive')
it would ask for your gmail account details and permission to establish the link

7.then we should add all the auxillary files to the colab file system and import necessary functions inside the google colab file

8. Then edit the paths for the datasets stored in the google drive and colab filesystem as follows,
DATA_ROOT = "/content/drive/MyDrive/datasets/kitti"
MODEL_ROOT = "/content/sample_data/model/validation" 

9. Then comment out functions to plot the data using functions setUpPlot, plot2DVertices, plot2DLabel, plot2DBox error

10. Run the the colab file and save the copy in the drive.


## Instruction 2