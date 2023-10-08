![ROS1](https://img.shields.io/badge/ROS1-blue)

![header](uploads/section_1/header_ros_setup.png)


Welcome to our first exercise for our [ROS](https://ros.org)  tasks that you will execute locally on your computer. We hope that you have already [setup your OS](https://github.com/ika-rwth-aachen/acdc/wiki/Setup-OS) and [set up your coding environment](https://github.com/ika-rwth-aachen/acdc/wiki/Setup-ROS-Coding-Environment). In our first exercise you will get more hands on practice with ROS, a popular software framework for robots and automated vehicles.

In this first exercise you will learn how to
* use the docker environment to *build* our ROS workspace
* *source* the build binaries and *launch* a sample ROS node
* stop running ROS nodes

## Contents
<!-- MarkdownTOC autolink="true" -->

- [Contents](#contents)
- [Docker environment](#docker-environment)
- [Start the Docker environment](#start-the-docker-environment)
- [Build the Workspace](#build-the-workspace)
- [Launch your first ROS package](#launch-your-first-ros-package)
- [Wrap-up](#wrap-up)
- [Troubleshooting](#troubleshooting)
	- [Hardware Acceleration](#hardware-acceleration)
- [Compilation fails with libGl.so error](#compilation-fails-with-libglso-error)

<!-- /MarkdownTOC -->


## Docker environment
Building complex code often needs many different libraries and frameworks that make our lives as software developer much easier, as we can reuse code that has already been developed by someone else. However, managing and installing  code dependencies is often cumbersome and time consuming. [Docker](https://www.docker.com/) is a convenient way to place our ROS workspace into an virtual environment where all code dependencies have already been installed and configured, so that you can directly start using ROS on your machine.

If you have not downloaded our docker image yet, you should now __pull__ (download) the image with the following command

```bash
docker pull rwthika/acdc:ros1-cuda-tf
```

## Start the Docker environment
We can start our docker environment by running the provided `run.sh` script which is placed in the `docker` directory. This script takes care of all necessary configurations to start an instance of the *docker image* which is called *docker container*. Furthermore, it *mounts* our whole `acdc` directory into the environment to the *internal* path `/home/rosuser/ws`.  Mounting a directory means, that all local changes of the files are mirrored into the environment and vice versa!


Now let's open two terminals on you Linux system and navigate to the `docker` directory inside of the cloned `acdc` repository. Then start the container by running the script
```bash
${REPOSITORY}/docker$ ./ros1_run.sh
```
in the first terminal. This will start an instance of the docker environment. Then repeat the `./ros1_run.sh` command in a second terminal to connect to a terminal inside the running container. You should now have a setup as in the following image.

![](uploads/section_1/two_terminals.png)

The left terminal was used to start the container and the right terminal starts the bash terminal inside the container and can be used to execute commands. If you want you can create more terminals by opening up a another terminal and running `./ros1_run.sh` again. This might become handy later if you want to open up other ROS tools like [RVIZ](https://wiki.ros.org/rviz) while running a node in a different terminal. 


## Build the Workspace
On start up, your current directory will be `catkin_workspace`, hence you can directly type [`catkin build`](https://catkin-tools.readthedocs.io/en/latest/verbs/catkin_build.html) into the terminal to build the whole workspace 
```bash
rosuser: ~/ws/catkin_workspace$ catkin build
```
Everything should compile successfully except some warnings. This may take a while depending on your PC. `catkin build` will build all packages in the `src` folder. 

A successful build process creates the following directories inside your catkin workspace:

![after_build](uploads/45f0e6ce6d0ca0bb2bc321fb0d023b6b/after_build.png)

*  `src` is unchanged and contains the source code of your packages 
*  `devel` contains the finished libraries and executable tools, as well as the important `setup.bash` script.
*  `build` contains temporary building files
*  `logs` contains log files of the building process

:information_source: If you cannot explain why your build process fails, it is sometimes worthwhile to clean the build artifacts before trying once again. To do so, you may use `catkin clean`. This command will remove all build artifacts and you can start building the workspace from scratch again.

Each terminal in which you want to use your newly built packages needs to "source" the generated `setup.bash` script:

```bash
rosuser: ~/ws/catkin_workspace$ source devel/setup.bash
```

If everything worked well, your workspace should be successfully compiled and sourced, which means you can start with executing your first ROS package. If you want to know more about what "sourcing a file" means, you may read [this article](https://www.theunixschool.com/2012/04/what-is-sourcing-file.html).


## Launch your first ROS package
To test if the packages were built correctly, we start a [flatland](https://github.com/avidbots/flatland) simulation and a vehicle controller that we will use later in our Coding Challenge. We have prepared two launch files that help you with this task.

You may execute the first launch file using this command in the *first terminal*:

```bash
roslaunch racing flatland_simulation.launch
```

Now, use a *second terminal* tab in the docker container and make sure that the catkin workspace is also sourced in this second terminal with `source devel/setup.bash`.

Then, start the vehicle controller in the second terminal:

```bash
roslaunch racing racing_controller.launch
```
If you see a racing cart driving through a circuit, you have installed all software and built our source code with success.

![ExampleVideo](uploads/section_1/rviz.gif)

Note that you can stop the execution of a program in a terminal with the command <kbd>Ctrl</kbd>+<kbd>C</kbd>. If you execute <kbd>Ctrl</kbd>+<kbd>C</kbd> in the initial terminal where you started the container, then the whole container will shut down and all other terminals or running processes will terminate.


*Congratulations, you may now proceed with the next exercise!*



## Wrap-up
* You learned that we use docker as an environment where we build and execute our ROS workspace
* You learned that we can use several terminals inside the docker environment to execute several programs simultaneously 
* You learned that you can use `catkin build` to build a ROS workspace
* You learned that after building it is necessary to *source* the workspace in each terminal
* You learned that you can terminate any program in the terminal by pressing <kbd>Ctrl</kbd>+<kbd>C</kbd>


:warning: In case you experienced errors, please revise the **Troubleshooting** section.

## Troubleshooting

### Hardware Acceleration
If the three yellow LiDAR-points are hardly visible (unlike in the gif), try to turn off hardware acceleration for the visualization.
```bash
echo "export LIBGL_ALWAYS_SOFTWARE=1" >> ~/.bashrc
```

## Compilation fails with libGl.so error
If you receive an error similar to the terminal output below. This is may due to a misplaced file in a NVIDIA display driver. If you are running an NVIDIA graphics card this requires you to link the misplaced file manually.

![Screenshot_libGl_error](uploads/290263a41f2905e28dab25e71e726c1e/Screenshot_libGl_error.png)

Creating the needed softlink is possible by executing the following two commands. The first will delete any existing link and the second will create a new one.

```bash
sudo rm /usr/lib/x86_64-linux-gnu/libGL.so
sudo ln -s /usr/lib/libGL.so.1 /usr/lib/x86_64-linux-gnu/libGL.so
```
