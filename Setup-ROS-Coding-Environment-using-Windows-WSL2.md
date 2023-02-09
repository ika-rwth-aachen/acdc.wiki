In this unit we will setup the WSL2 (Windows Subsystem for Linux version2) environment, which is necessary to complete the ROS exercises.

## Contents
<!-- MarkdownTOC autolink="true" -->

- [Set up the WSL2 Environment](#set-up-the-WSL-2-Environment)
- [Install the git and Clone `acdc` Repository](#clone-acdc-repository)
- [Install Docker](#install-docker)
- [Install: VcXSrv X-Server](#Install-VcXSrv-X-Server)
- [Install the vscode and add wsl extension](#install-the-vscode-and-add-wsl-extension)
- [Download Docker Images](#download-docker-images)
- [Start Docker Container](#start-docker-container)


<!-- /MarkdownTOC -->


In order to run the code in the acdc github repository, it is necessary to install the ROS(Robot operating system) inside the Linux distribution Ubuntu. However for the Windows users, it will demand them to either dual-boot system or install the Virtual Machine inside the windows to use the Ubuntu. The one of the alternative for them, is to use the WSL provided by the Windows from the command line. Below we have provided the steps on how they can set up the WSL 2 for the windows and use it to run the acdc code inside it.
  

## Set up the WSL 2 Environment

- **Step 0** - Open the powershell with administrator rights 
![grafik](https://user-images.githubusercontent.com/64723708/216048085-21fd0feb-f60c-4541-9987-399e5bbfc1aa.png)
![grafik](https://user-images.githubusercontent.com/64723708/216048361-5e34f8da-9742-4537-96eb-3d7241b191c2.png)

 and For simplicity, we generally recommend using the 

```bash 
wsl --install -d Ubuntu
```
![grafik](https://user-images.githubusercontent.com/64723708/217277295-2b6fba0d-2ff5-46dc-8191-faaf8fae98c8.png)

# Create the username and password for the WSL Ubuntu instance and click ok(Do remember them) 


### If this instruction works then you should skip **Step 1 to Step 3**

[WSL2 install](https://learn.microsoft.com/en-us/windows/wsl/install) to install Windows Subsystem for Linux, but if you're running an older build of Windows, that may not be supported. We have included the manual installation steps below.

- **Step 1** - Enable the Windows Subsystem for Linux
```bash
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
```

- **Step 2** - Check requirements for running WSL 2

   To update to WSL 2, you must be running Windows 10...

    For x64 systems: Version 1903 or later, with Build 18362 or later.
    For ARM64 systems: Version 2004 or later, with Build 19041 or later.

- **Step 3** - Enable Virtual Machine feature

Before installing WSL 2, you must enable the Virtual Machine Platform optional feature. Your machine will require [virtualization capabilities](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting#error-0x80370102-the-virtual-machine-could-not-be-started-because-a-required-feature-is-not-installed) to use this feature.

Open PowerShell as Administrator and run:
```bash
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
```

Restart your machine to complete the WSL install and update to WSL 2.

- **Step 4** - Download the Linux kernel update package
Check the version of the wsl as 2 using following command from the powershell/command-line

```bash
wsl -l -v
```

![grafik](https://user-images.githubusercontent.com/64723708/216049491-96713cdf-a597-4109-b2cf-b2b9a291f2a7.png)

If it is 2 that is fine, if not try to install the neccesary kernel from this website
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

- **Step 5** - Set WSL 2 as your default version

Open PowerShell and run this command to set WSL 2 as the default version when installing a new Linux distribution:
```bash
wsl --set-default-version 2
```
![grafik](https://user-images.githubusercontent.com/64723708/216049260-5155bae3-9454-4975-bc04-6b9103697df3.png)

- **Step 6** - First navigate to the Ubuntu with the following command,
```bash
wsl
```
## Install git and clone the acdc repository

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

We suggest you to navigate to the directory `~/Documents` which is located in you `~/home` directory and clone the `acdc` repository there with the following command
```bash 
cd Documents/
```

```bash 
git clone --recurse-submodules https://github.com/ika-rwth-aachen/acdc.git
```

**Note** that you can clone the repository to any directory on your machine you want. This might be `~/Documents/acdc` or `~/acdc` or some other directory.

## Install Docker
Docker is a tool designed to make it easier to create, deploy, and run applications by using **containers**. Containers are a **standardized unit** of software that allows developers to isolate their application from its environment and distribute safely it to any other environment. For the ACDC course, we created such a standardized container that allows every student to run our code without any manual installations of libraries or other programs. The requirements to use our container are an installation of **Docker Version 19.03 or later**. 

A. Install Docker:

1. Start by removing any old Docker related installations

On Windows: From the powershell, go to the Docker Desktop and uninstall it

On WSL2:

Uninstall the Docker Engine, CLI, containerd, and Docker Compose packages:

 
```bash
sudo apt-get purge docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin docker-ce-rootless-extras
```


Images, containers, volumes, or custom configuration files on your host aren’t automatically removed. To delete all images, containers, and volumes:

```bash
sudo rm -rf /var/lib/docker
```

```bash
sudo rm -rf /var/lib/containerd
```

You must delete any edited configuration files manually.

 test whether docker has been uninstalled or not with the following command,

```bash
sudo apt remove docker docker-engine docker.io containerd runc
```

2. Install using the repository

Before you install Docker Engine for the first time on a new host machine, you need to set up the Docker repository. Afterward, you can install and update Docker from the repository.

##Set up the repository

a. Add Docker’s official GPG key:

```bash
sudo mkdir -m 0755 -p /etc/apt/keyrings
```

```bash
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
```

b. Update the apt package index and install packages to allow apt to use a repository over HTTPS:

```bash
sudo apt-get update
```

```bash
sudo apt-get install \
    ca-certificates \
    curl \
    gnupg \
    lsb-release
```

c. Use the following command to set up the repository:

```bash
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

d. Install Docker Engine

 Update the apt package index:

```bash
sudo apt-get update
```

## If you are receiving a GPG error when running apt-get update, then try below fix otherwise skip that step,

Your default [umask](https://en.wikipedia.org/wiki/Umask) may be incorrectly configured, preventing detection of the repository public key file. Try granting read permission for the Docker public key file before updating the package index:
```bash
sudo chmod a+r /etc/apt/keyrings/docker.gpg
sudo apt-get update
```

e. Install Docker Engine, containerd, and Docker Compose.

```bash
sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

f. First run the docker service,
```bash
sudo service docker start
```


Verify that the Docker Engine installation is successful by running the hello-world image:

```bash
sudo docker run hello-world
```


3. To [Run the Docker daemon as a non-root user (Rootless mode)](https://docs.docker.com/engine/security/rootless/).

To create the docker group and add your user:

Create the docker group.

```bash
sudo groupadd docker
```

Add your user to the docker group.

```bash
sudo usermod -aG docker $USER
```

Log out and log back in so that your group membership is re-evaluated.

```bash
exit
```

```bash
wsl --shutdown
```
and again open the powershell/command line, enter the wsl

```bash
wsl
```

4. Verify that you can run docker commands without sudo.
First run the docker service,

```bash
sudo service docker start
```

```bash
docker run hello-world
```


-------

A. Install Docker:

1. Start by removing any old Docker related installations

On Windows: From the powershell, go to the Docker Desktop and uninstall it
    
On WSL2:

```bash
sudo apt remove docker docker-engine docker.io containerd runc
```

2. Install Docker, you can ignore the warning from Docker about using WSL
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
```

```bash
sudo sh get-docker.sh
```

3. Add your user to the Docker group
```bash
sudo usermod -aG docker $USER
```

4. Install Docker Compose v2
```bash
sudo apt-get update && sudo apt-get install docker-compose-plugin
```

5. Sanity check that both tools were installed successfully
```bash
docker --version
```

```bash
docker compose version
```
6. Using Ubuntu 22.04 or Debian 10 / 11? You need to do 1 extra step for iptables
 compatibility, you'll want to choose option (1) from the prompt to use iptables-legacy.

```bash
sudo update-alternatives --config iptables
```
7. 
```bash
sudo dockerd
```

and then open the neew terminal, powershell >> wsl >> then use docker in this terminal

```bash
docker ps
```
A. Install the docker [install docker](https://dev.solita.fi/2021/12/21/docker-on-wsl2-without-docker-desktop.html)

1. Start by removing any old Docker related installations

On Windows: From the powershell, go to the Docker Desktop and uninstall it
    
On WSL2:

```bash
sudo apt remove docker docker-engine docker.io containerd runc
```

2. Continue on WSL2 with the following,

a. Install pre-required packages

```bash
sudo apt update
```

```bash
sudo apt install --no-install-recommends apt-transport-https ca-certificates curl gnupg2
```

b. Configure package repository

```bash
source /etc/os-release
```

```bash
curl -fsSL https://download.docker.com/linux/${ID}/gpg | sudo apt-key add -
```

```bash
echo "deb [arch=amd64] https://download.docker.com/linux/${ID} ${VERSION_CODENAME} stable" | sudo tee /etc/apt/sources.list.d  /docker.list
```
```bash
sudo apt update
```

c. Install Docker

```bash
sudo apt install docker-ce docker-ce-cli containerd.io
```
   
d. Add user to group

```bash
sudo usermod -aG docker $USER
```

e. Configure dockerd

```bash
DOCKER_DIR=/mnt/wsl/shared-docker
```

```bash
mkdir -pm o=,ug=rwx "$DOCKER_DIR"
```

```bash
sudo chgrp docker "$DOCKER_DIR"
```

```bash
sudo mkdir /etc/docker
```

f. install the gedit editor,

```bash
sudo apt-get install gedit
```

Edit docker daemon.json file 

```bash
sudo gedit /etc/docker/daemon.json
```

 Add the following code to this json file and save it
```bash
{
    "hosts": ["unix:///mnt/wsl/shared-docker/docker.sock"]
}
 ```
 Test your installation of docker with 

  ```bash
  docker run hello-world
  ```

----

## Install the vscode and add wsl extension

1. Install the [vscode](https://code.visualstudio.com/download) for the windows from available options, follow the instructions and set it up .

![grafik](https://user-images.githubusercontent.com/64723708/217212511-c54ad6cb-b1d7-4e99-9554-7294afca9d49.png)


2. In order to use the vs code inside the wsl, you will need the WSL extension for the VS Code, 

  ### Open Visual studio code from command line >> click on "Extensions" >> Search for "WSL" and click on it >> Click on the Install
   
   ![grafik](https://user-images.githubusercontent.com/64723708/217215336-ecd32a9a-caa0-4486-8da8-03f609aac732.png)





## Download Docker Images
For the ACDC exercises we already created and compiled a container and uploaded it to [Dockerhub](https://hub.docker.com/). Dockerhub is a public registry where it is possible to upload and download docker images. You can find the docker image that is necessary for executing this repository in the following link

- [https://hub.docker.com/r/rwthika/acdc/tags](https://hub.docker.com/r/rwthika/acdc/tags)

All libraries to run the notebooks are already compiled into the image and you can simply download it and use it on your linux machine.
You can __pull__ (download) the image with the following command

```bash
docker pull rwthika/acdc:latest
```
This might need some time, depending on your internet connection. Also make sure, that you Linux/MacOS system has enough disk space available.

## Install VcXSrv X-Server: 
To run applications with graphical output (RViz), you need to install an X Server on Windows. 

Download the VcXSrv X-server from the [link](https://sourceforge.net/projects/vcxsrv/) and click on the executable in the download folder and complete the installation
After you have installed VcXsrv, you also need to configure WSL to use it. To do so modify you .bashrc as follows
```bash
echo "export DISPLAY=:0" >> ~/.bashrc
source ~/.bashrc
```

enable X-forwarindg by setting DISPLAY in .bashrc
open the /.bashrc and paste following code at the end,
```bash
  # WSL2 (only works with OpenConnect)
  export DISPLAY=$(ip route list default | awk '{print $3}'):0 # WSL2

  # WSL1 (also works with Cisco AnyConnect)
  export DISPLAY="localhost:0.0"
```

Finally, launch VcXsrv from the start menu. You can keep all default settings except Native opengl which needs to be unchecked. Otherwise applications such as rviz do not run as expected.




## Start Docker Container
Every time To open the new terminal, open the powershell/command line >> type "wsl" >>enter
 
Navigate to the local directory `Documents/acdc/docker/` and execute `./run.sh`.

```bash 
cd Documents/acdc/docker/
```
./run.sh
```

This will start an **Docker container** instance based on the **Docker image** `rwthika/acdc:latest`, in which ROS and all required libraries are preinstalled. You can stop the container by pressing <kbd>Ctrl</kbd>+<kbd>C</kbd> in the terminal. If everything is setup correctly you will see the following:

```bash
GPUs: none

Starting container ...
  Name: ros
  Image: rwthika/acdc:latest


The container is running.

Execute the run script again from another terminal to open a shell in the container.
Alternatively, the container could have been launched with '-a' to attach directly.
Press Ctrl+Z followed and issue 'bg' to put this process into the background.
Press Ctrl+C to stop the container.
```

Now, open a second terminal(open the powershell/command line >> type "wsl" >>enter) and navigate again to  `Documents/acdc/docker/` . Then, execute `./run.sh` again to open a shell inside the running container.


```bash 
cd Documents/acdc/docker/
```
./run.sh
```
 You should see this:

```bash
Attaching to running container ...
  Name: ros
  Image: rwthika/acdc:latest

=== ROS Docker Container =======================================================

Container setup:
- Ubuntu: 20.04.4 LTS (Focal Fossa) (user: rosuser, password: rosuser)
- Architecture: x86_64
- CUDA: 11.2.152
- cuDNN: 8.1.0
- TensorRT: 7.2.2
- Python: 3.8.10
- TensorFlow Python: 2.8.0
- TensorFlow C/C++: 2.8
- ROS: noetic
- CMake: 3.16.3

Available GPUs: 0


Template Commands: (https://gitlab.ika.rwth-aachen.de/automated-driving/docker#templates)
- Create new ROS package:            ros-add-package
  - Add node to package:               ros-add-node
  - Add nodelet to package:            ros-add-nodelet
- Initialize ROS GitLab repository:  ros-init-repo

rosuser@<HOST>:~/ws/catkin_workspace$ 
```

The whole `acdc` folder is mounted from your host file system into the container. That means, all changes in the source codes or other files are mirrored into the container, and vice-versa! Note that your current working directory *inside the container* is `/home/rosuser/ws/catkin_workspace`. You basically have now a second Linux System running on your machine inside a Docker container.


## Docker GUI Test
Please test if the GUI is working for you. Please run `rqt` in the terminal. An empty window should pop up now:

![image](uploads/b96405868b7b90f78e5b6495d92c0038/image.png)

:warning: In case you experienced errors during the GUI test, please revise the **Troubleshooting** section below.


## Docker RVIZ Test
We also want to test if [RVIZ](https://wiki.ros.org/rviz) is working for you. RVIZ is an important 3D visualization tool for ROS. Now, you can press <kbd>Ctrl</kbd>+<kbd>C</kbd> in the terminal where you ran `rqt` in order to cancel it. Open another (3rd) terminal and run `./run.sh` to enter the container. 

Now you have three terminals. Execute `roscore` in the second one to start a ROS Master and execute `rviz` in the third one to start RVIZ:

1. Initial `./run.sh`
2. Execute `roscore` in the container
3. Execute `rviz` in the container

You should now see an empty RVIZ window as in the image below

![image](uploads/empty_rviz.png)


Congratulations, you successfully set up your coding environment! You may now press <kbd>Ctrl</kbd>+<kbd>C</kbd> in the terminal where you opened `rviz` to close the application again.

If that is working, please read the `Hints` below and continue with the next tutorial. There, we will compile the code in the workspace and then test the first ROS application.

:warning: In case you experienced errors during the RVIZ test, please revise the **Troubleshooting** section below.


##  Hints
- You can escape the container by just writing ```exit``` or pressing <kbd>Ctrl</kbd>+<kbd>C</kbd> in the container's terminal.
- You can attach to the same container multiple times by calling ```./run.sh``` again in several terminals.
- When using the `./run.sh` script: directories `catkin_workspace` and `bag` are shared both on your host machine and the docker container! That means you can drop of files (such as `.bag` files) into `bag` and access them from the container. Further, you can edit the code from your local machine and all changes also happen in the container.


Thank You!

Debugging Errors:
1. If you get following error because of the incorrect timezone,

```bash
Hit:1 ubuntu bionic InRelease
Ign:3 linux/chrome/deb stable InRelease                   
Get:2 /ubuntu bionic-updates InRelease [88.7 kB]   
Get:5 /linux/chrome/deb stable Release [943 B]             
Get:6 http://dl.google.com/linux/chrome/deb stable Release.gpg [819 B]         
Get:4 http://us.archive.ubuntu.com/ubuntu bionic-backports InRelease [74.6 kB] 
Get:7 http://security.ubuntu.com/ubuntu bionic-security InRelease [83.2 kB]    
Reading package lists... Done                                 
E: Release file for http://dl.google.com/linux/chrome/deb/dists/stable/Release is not valid yet (invalid for another 2h 45min 28s). Updates for this repository will not be applied.
E: Release file for http://us.archive.ubuntu.com/ubuntu/dists/bionic-updates/InRelease is not valid yet (invalid for another 4h 34min 33s). Updates for this repository will not be applied.
E: Release file for http://us.archive.ubuntu.com/ubuntu/dists/bionic-backports/InRelease is not valid yet (invalid for another 1h 22min 16s). Updates for this repository will not be applied.
E: Release file for http://security.ubuntu.com/ubuntu/dists/bionic-security/InRelease is not valid yet (invalid for another 4h 32min 36s). 
```
you can use the following commands to fix this,
```bash
sudo apt install ntp 
sudo service ntp restart 
```

[1](https://pureinfotech.com/uninstall-wsl2-windows-10/)
[2](https://pureinfotech.com/install-wsl-windows-11/)
[3](https://learn.microsoft.com/en-us/windows/wsl/install)
[4](https://docs.docker.com/engine/install/ubuntu/#install-from-a-package)
[5](https://docs.docker.com/engine/install/linux-postinstall/)
