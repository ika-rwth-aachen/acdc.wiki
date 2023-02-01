
In this unit we will setup the WSL2(Windows Subsystem for Linux version2) environment, which is necessary to complete the ROS exercises.

## Contents
<!-- MarkdownTOC autolink="true" -->

- [Set up the WSL2 Environment](#set-up-the-WSL-2-Environment)
- [Install Docker](#install-docker)
- [Download Docker Images](#download-docker-images)
- [Install the git and Clone `acdc` Repository](#clone-acdc-repository)
- [Install: VcXSrv X-Server- test it](#Install-VcXSrv-X-Server-test-it)
- [Start Docker Container](#start-docker-container)
- [Start the ros environment](#start-the-ros-environment)

<!-- /MarkdownTOC -->


In order to run the code in the acdc github repository, it is necessary to install the ROS(Robot operating system) inside the Linux distribution Ubuntu. However for the Windows users, it will demand them to either dual-boot system or install the Virtual Machine inside the windows to use the Ubuntu. The one of the alternative for them, is to use the WSL provided by the Windows from the command line. Below we have provided the steps on how they can set up the WSL 2 for the windows and use it to run the acdc code inside it.
  

## Set up the WSL 2 Environment
- Step 0 - Open the powershell with administrator rights 
![grafik](https://user-images.githubusercontent.com/64723708/216048085-21fd0feb-f60c-4541-9987-399e5bbfc1aa.png)
![grafik](https://user-images.githubusercontent.com/64723708/216048361-5e34f8da-9742-4537-96eb-3d7241b191c2.png)

 and For simplicity, we generally recommend using the 

   ```bash 
         wsl --install -d Ubuntu
   ```


![grafik](https://user-images.githubusercontent.com/64723708/216050390-c54dfffb-aa05-4757-9f41-701aa362003a.png)

### If this instruction works then you should skip step 1-step 3

[wsl install](https://learn.microsoft.com/en-us/windows/wsl/install) to install Windows Subsystem for Linux, but if you're running an older build of Windows, that may not be supported. We have included the manual installation steps below.

- Step 1 - Enable the Windows Subsystem for Linux
   ```bash
       dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
   ```

- Step 2 - Check requirements for running WSL 2

   To update to WSL 2, you must be running Windows 10...

    For x64 systems: Version 1903 or later, with Build 18362 or later.
    For ARM64 systems: Version 2004 or later, with Build 19041 or later.

- Step 3 - Enable Virtual Machine feature

Before installing WSL 2, you must enable the Virtual Machine Platform optional feature. Your machine will require [virtualization capabilities](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting#error-0x80370102-the-virtual-machine-could-not-be-started-because-a-required-feature-is-not-installed) to use this feature.

Open PowerShell as Administrator and run:
```bash
    dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
```

Restart your machine to complete the WSL install and update to WSL 2.

- Step 4 - Download the Linux kernel update package
Check the version of the wsl as 2 using 

```bash
   wsl -l -v
```
![grafik](https://user-images.githubusercontent.com/64723708/216049491-96713cdf-a597-4109-b2cf-b2b9a291f2a7.png)

if it is 2 that is fine, if not try to install the neccesary kernel from this website
Download the latest package:
        [WSL2 Linux kernel update package for x64 machines](https://wslstorestorage.blob.core.windows.net/wslblob/wsl_update_x64.msi)
Note:
If you're using an ARM64 machine, please download the [ARM64 package](https://wslstorestorage.blob.core.windows.net/wslblob/wsl_update_arm64.msi) instead. If you're not sure what kind of machine you have, open Command Prompt or PowerShell and enter: 
```bash
    systeminfo | find"System Type" 
``` 
Caveat: On non-English Windows versions, you might have to modify the search text, translating the "System Type" string. You may also need to escape the quotations for the find command.
    Run the update package downloaded in the previous step. (Double-click to run - you will be prompted for elevated permissions, select ‘yes’ to approve this installation.)

Once the installation is complete, move on to the next step - setting WSL 2 as your default version when installing new Linux distributions. (Skip this step if you want your new Linux installs to be set to WSL 1).

- Step 5 - Set WSL 2 as your default version

Open PowerShell and run this command to set WSL 2 as the default version when installing a new Linux distribution:
```bash
    wsl --set-default-version 2
```
![grafik](https://user-images.githubusercontent.com/64723708/216049260-5155bae3-9454-4975-bc04-6b9103697df3.png)


## install git and clone the acdc repository
## Install: VcXSrv X-Server- test it with the x clock

    Launch-Options: :0 -multiwindow -clipboard -nowgl -ac 
## install Docker

Now lets install the docker tool inside the WSL Ubuntu environment,
```bash
    sudo apt install docker.io
```

if you are using the docker desktop then make sure you remove the wsl2 as it's backend.
## Install software packages via apt on Ubuntu

In Ubuntu, you can install and update software packages via the terminal ([Tutorial](https://tutorials.ubuntu.com/tutorial/command-line-for-beginners#2)), which is called **bash** in our case. The "Advanced Package Tool" apt is called from the terminal (terminal=command line interface).
Download information and updates about new packages from remote package-hosting repositories:

```bash
sudo apt update
```

Now, install the latest package versions.

```bash
sudo apt upgrade
```

Now that you have an up-to-date Ubuntu distribution, you can install additional packages that might be required to clone our repositories or to execute Docker. 

*  Git (package `git`) is a version control system, which we use for
   * exchanging source code in between tutors and students
   * tracking changes in the source code during development
   * creating different so-called branches of the code, e.g. for individual exercises
   * If needed, check out this [cheat sheet](https://www.google.com/url?sa=t&rct=j&q=&esrc=s&source=web&cd=1&ved=2ahUKEwjRt92FycPlAhUBYlAKHToOBREQFjAAegQIABAC&url=https%3A%2F%2Fabout.gitlab.com%2Fimages%2Fpress%2Fgit-cheat-sheet.pdf&usg=AOvVaw2aQ2fhWOuLJ1WkQ6bZGjQu) for the most important git commands.

Install `git` on Ubuntu using the following command:
```bash
sudo apt install git-all
```

Other libraries are currently not necessary to install, because we will use a Docker environment to compile and run our exercises.
## Download the docker image
## build it and Run the container
## Test it





Start a terminal on your Linux/MacOS system and navigate to a directory where you want to store the `acdc-notebooks` repository. If you have never used a Unix-Shell (terminal) before, we strongly suggest you to do an [online tutorial](https://ubuntu.com/tutorials/command-line-for-beginners#1-overview) before you start this course. 

We suggest you to navigate to the directory `~/Documents` which is located in you `~/home` directory and clone the `acdc-notebooks` repository there with the following command

```bash 
git clone https://github.com/ika-rwth-aachen/acdc-notebooks.git
```

* Note that you can clone the repository to any directory on your machine you want. This might be `~/Documents/acdc-notebooks` or `~/acdc-notebooks` or some other directory.

After cloning, your local `acdc-notebooks` directory should have the same contents like you can see in the following:

```
.
├── assets
├── docker
│   ├── docker_build.sh
│   ├── Dockerfile
│   ├── docker_push.sh
│   ├── docker_run.sh
│   ├── docker_run_tests.sh
│   └── requirements.txt
├── index.ipynb
├── README.md
├── section_1_introduction_and_ros
│   ├── 1_introduction_to_python_and_jupyter_notebooks.ipynb
│   ├── 2_introduction_to_numpy.ipynb
│   └── images
├── section_2_sensor_data_processing
│   ├── 1_semantic_image_segmentation.ipynb
│   ├── 2_augmentation_semantic_image_segmentation.ipynb
│   ├── 3_semantic_pcl_segmentation.ipynb
│   ├── 4_semantic_pcl_segmentation_boosting.ipynb
│   ├── 5_object_detection.ipynb
│   ├── 6_grid_mapping.ipynb
│   ├── 7_cam_semantic_grid_mapping.ipynb
│   ├── datasets
│   ├── grid_mapping
│   ├── ipm_assets
│   ├── object_detection
│   ├── object_detection_pretrained_model
│   ├── point_pillars_repo
│   ├── segmentation_utils
│   └── tensorflow_datasets
├── section_3_data_fusion
├── section_4_vehicle_guidance
│   ├── 1_route_planning.ipynb
│   ├── maps
│   └── route_planning_utils.py
└── section_5_connected_driving

```


## Install Docker
Docker is a tool designed to make it easier to create, deploy, and run applications by using **containers**. Containers are a **standardized unit** of software that allows developers to isolate their application from its environment and distribute safely it to any other environment. For the ACDC course, we created such a standardized container that allows every student to run our code without any manual installations of libraries or other programs. The requirements to use our container are an installation of **Docker Version 19.03 or later**. 

For the installation of docker, we refer to the official installation guide:
 
- **Ubuntu**: [https://docs.docker.com/engine/install/ubuntu/](https://docs.docker.com/engine/install/ubuntu/)
- **MacOS**: [https://docs.docker.com/desktop/install/mac-install/](https://docs.docker.com/desktop/install/mac-install/)
- Test your installation of docker with 
  ```bash
  sudo docker run hello-world
  ```
- **Note** that you will have to execute the docker commands with **root-privileges** (`sudo`) if you have not added your user to a docker group [https://docs.docker.com/engine/install/linux-postinstall/#manage-docker-as-a-non-root-user](https://docs.docker.com/engine/install/linux-postinstall/#manage-docker-as-a-non-root-user)
- Now it should work without `sudo`(You need to restart your machine after the previous step): 
  ```bash
  docker run hello-world
  ```


## Download Docker Images
For the ACDC Notebook exercises we already created and compiled a container and uploaded it to [Dockerhub](https://hub.docker.com/). Dockerhub is a public registry where it is possible to upload and download docker images. You can find the docker image that is necessary for executing this repository in the following link

- [https://hub.docker.com/r/rwthika/acdc-notebooks/tags](https://hub.docker.com/r/rwthika/acdc-notebooks/tags)

All libraries to run the notebooks are already compiled into the image and you can simply download it and use it on your linux machine.
You can __pull__ (download) the image with the following command

```bash
docker pull rwthika/acdc-notebooks:latest
```
This might need some time, depending on your internet connection. Also make sure, that you Linux/MacOS system has enough disk space available.


## Start Docker Container
Navigate to the local directory `${REPOSITORY}/docker` and execute `./run.sh`. This will start an **Docker container** instance based on the **Docker image** `rwthika/acdc-notebooks:latest`, in which all required libraries are preinstalled. You can stop the container by pressing <kbd>Ctrl</kbd>+<kbd>C</kbd> in the terminal. If everything is setup correctly you will see the following:

![](uploads/terminal_start_jupterlab.png)

The run script will invoke `jupyter lab` and a unique link is created for your personal Jupyter Hub instance that is now running on your machine. You will see something like the following output:

```bash
To access the server, open this file in a browser:
    file:///home/jovyan/.local/share/jupyter/runtime/jpserver-7-open.html
Or copy and paste one of these URLs:
    http://85149ed6c0bf:8888/lab?token=3441575a9ce46b834f6cc5423f37f4234a522d655d7e6d74
 or http://127.0.0.1:8888/lab?token=3441575a9ce46b834f6cc5423f37f4234a522d655d7e6d74
```

Now you can click on one of the links which will open a new window with JupyterLab in your browser. 

![](uploads/jupyterlab.png)

Note, the whole `acdc-notebooks` folder is mounted from your host file system into the container. That means, all changes in the source codes or Jupyter Notebooks or other files are mirrored into the container, and vice-versa!


__Perfect! Your JupyterLab is now setup. You can now navigate with file manager to the directory `acdc` and start with your first coding task.__


## Start the JupyterLab introduction notebook

Use the JupyterLab environment to navigate to the directory `section_1_introduction_and_ros` then open the notebook `1_introduction_to_python_and_jupyter_notebooks.ipynb` to start with an optional introduction to JupyterLab, Jupyter Notebooks and Python. You should see something like in the following image. This exercise is optional and only recommended if you do not have any exdpierences with JupyterLab, Jupyter Notebooks and Python.

![](uploads/jupyterlab_start.png)