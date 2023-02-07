In this unit we will setup the WSL2(Windows Subsystem for Linux version2) environment, which is necessary to complete the ROS exercises.

## Contents
<!-- MarkdownTOC autolink="true" -->

- [Set up the WSL2 Environment](#set-up-the-WSL-2-Environment)
- [Install the git and Clone `acdc` Repository](#clone-acdc-repository)
- [Install Docker](#install-docker)
- [Download Docker Images](#download-docker-images)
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

First navigate to the Ubuntu with the following command,
```bash
 wsl
```
## install git and clone the acdc repository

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
git clone https://github.com/ika-rwth-aachen/acdc.git
```

* Note that you can clone the repository to any directory on your machine you want. This might be `~/Documents/acdc` or `~/acdc` or some other directory.

## Install Docker
Docker is a tool designed to make it easier to create, deploy, and run applications by using **containers**. Containers are a **standardized unit** of software that allows developers to isolate their application from its environment and distribute safely it to any other environment. For the ACDC course, we created such a standardized container that allows every student to run our code without any manual installations of libraries or other programs. The requirements to use our container are an installation of **Docker Version 19.03 or later**. 

A. install the docker [install docker](https://dev.solita.fi/2021/12/21/docker-on-wsl2-without-docker-desktop.html)

1. Start by removing any old Docker related installations

    On Windows:
    ```bash
        uninstall Docker Desktop
    ```
    
    On WSL2:
   ```bash
       sudo apt remove docker docker-engine docker.io containerd runc
   ```
2. Continue on WSL2 with the following,\

a. Install pre-required packages\

        ```bash
          sudo apt update
          sudo apt install --no-install-recommends apt-transport-https ca-certificates curl gnupg2
        ```
b. Configure package repository\

        ```bash
            source /etc/os-release
            curl -fsSL https://download.docker.com/linux/${ID}/gpg | sudo apt-key add -
            echo "deb [arch=amd64] https://download.docker.com/linux/${ID} ${VERSION_CODENAME} stable" | sudo tee /etc/apt/sources.list.d  /docker.list
           sudo apt update
        ```

c. Install Docker\

        ```bash
            sudo apt install docker-ce docker-ce-cli containerd.io
        ```
   
d. Add user to group\

       ```bash
            sudo usermod -aG docker $USER
       ```

e. Configure dockerd\

        ```bash
            DOCKER_DIR=/mnt/wsl/shared-docker
            mkdir -pm o=,ug=rwx "$DOCKER_DIR"
            sudo chgrp docker "$DOCKER_DIR"
            sudo mkdir /etc/docker
        ```

f. Edit docker daemon.json file \
        ```bash
            sudo <your_text_editor> /etc/docker/daemon.json
        ```
 Add the following code to this json file and save it\
         ```bash
             {
                "hosts": ["unix:///mnt/wsl/shared-docker/docker.sock"]
             }
         ```
 
## Install the vscode and add wsl extension
1. Install the [vscode](https://code.visualstudio.com/download) for the windows from available options, 
![grafik](https://user-images.githubusercontent.com/64723708/217212511-c54ad6cb-b1d7-4e99-9554-7294afca9d49.png)

follow the instructions and set it up .
2. In order to use the vs code inside the wsl, you will need the WSL extension for the VS Code, 
   Open Visual studio code from command line >> click on "Extensions" >> Search for "WSL" >> Click on the Install
   
   ![grafik](https://user-images.githubusercontent.com/64723708/217215336-ecd32a9a-caa0-4486-8da8-03f609aac732.png)

3. update the daemon.json file, here open wsl and type this and save it,  code /etc/docker/daemon.json
For the installation of docker,
[another try](https://medium.com/geekculture/run-docker-in-windows-10-11-wsl-without-docker-desktop-a2a7eb90556d) we refer to the official installation guide:
# Im stuck here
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
For the ACDC exercises we already created and compiled a container and uploaded it to [Dockerhub](https://hub.docker.com/). Dockerhub is a public registry where it is possible to upload and download docker images. You can find the docker image that is necessary for executing this repository in the following link

- [https://hub.docker.com/r/rwthika/acdc/tags](https://hub.docker.com/r/rwthika/acdc/tags)

All libraries to run the notebooks are already compiled into the image and you can simply download it and use it on your linux machine.
You can __pull__ (download) the image with the following command

```bash
docker pull rwthika/acdc:latest
```
This might need some time, depending on your internet connection. Also make sure, that you Linux/MacOS system has enough disk space available.

# Install: VcXSrv X-Server
[install vcx server](https://sourceforge.net/projects/vcxsrv/)

    Launch-Options: :0 -multiwindow -clipboard -nowgl -ac 

## Start Docker Container
Navigate to the local directory `${REPOSITORY}/docker` and execute `./run.sh`. This will start an **Docker container** instance based on the **Docker image** `rwthika/acdc:latest`, in which all required libraries are preinstalled. You can stop the container by pressing <kbd>Ctrl</kbd>+<kbd>C</kbd> in the terminal. If everything is setup correctly you will see the following:


