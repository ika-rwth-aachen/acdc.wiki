![](uploads/assets/header_image.png)

# Automated and Connected Driving Challenges - Wiki

Our course provides students the possibility to develop and test automated driving functions step by step. We provide insights into the prototypical development of an automated vehicle. The software modules are implemented in the so-called **Robot Operating System (ROS)**. Students learn how automated vehicles process sensor data, how they compute an environment model and how they plan and follow trajectories.

## Contents

- [Automated and Connected Driving Challenges - Wiki](#automated-and-connected-driving-challenges---wiki)
  - [Contents](#contents)
  - [Communication](#communication)
  - [Installations](#installations)
  - [Additional pages](#additional-pages)
- [ACDC Notebook Exercises](#acdc-notebook-exercises)
    - [Section 1: Introduction \& Robot Operating System](#section-1-introduction--robot-operating-system)
    - [Section 2: Sensor Data Processing](#section-2-sensor-data-processing)
    - [Section 3: Object Fusion and Tracking](#section-3-object-fusion-and-tracking)
    - [Section 4: Vehicle Guidance](#section-4-vehicle-guidance)
    - [Section 5: Connected Driving](#section-5-connected-driving)
- [ACDC ROS Exercises](#acdc-ros-exercises)
    - [Section 1: Introduction \& Robot Operating System](#section-1-introduction--robot-operating-system-1)
    - [Section 2: Sensor Data Processing](#section-2-sensor-data-processing-1)
    - [Section 3: Object Fusion and Tracking](#section-3-object-fusion-and-tracking-1)
    - [Section 4: Vehicle Guidance](#section-4-vehicle-guidance-1)
    - [Section 5: Connected Driving](#section-5-connected-driving-1)
  - [Exercise Solutions](#exercise-solutions)
  - [FAQ](#faq)
  - [References](#references)



## Communication

If you have **questions** regarding the theory presented in the course, feel free to open a new topic in the edX forum. You can access the forum via a sidebar in each unit. You may also try to help others who have questions regarding the theory. Again, we are happy for any collaboration happening between students.

* [ACDC MOOC forum on edX](https://www.edx.org/learn/automation/rwth-aachen-university-automated-and-connected-driving-challenges)

If you find **errors** in our code, or you have suggestions for code improvement, and you have created a GitHub account, feel free to create an issue in our repositories, depending on whether your problem concerns the notebooks or the ROS code.

* [Issues regarding ACDC ROS](https://github.com/ika-rwth-aachen/acdc/issues)
* [Issues regarding ACDC Notebooks](https://github.com/ika-rwth-aachen/acdc-notebooks/issues)


Feel free to take a look at other participants' issues and try to help them. We are happy for any collaboration happening between students.

## Installations
If you have not yet set up your coding environment, please go to [Setup OS](https://github.com/ika-rwth-aachen/acdc/wiki/Setup-OS) first.
*  [Setup OS](https://github.com/ika-rwth-aachen/acdc/wiki/Setup-OS)
   *  [Setup Coding Environment on Ubuntu](https://github.com/ika-rwth-aachen/acdc/wiki/Setup-ROS-Coding-Environment)
   *  [Setup Coding Environment on Windows WSL2](https://github.com/ika-rwth-aachen/acdc/wiki/Setup-ROS-Coding-Environment-using-Windows-WSL2)
*  [Setup JupyterLab Coding Environment on Ubuntu](https://github.com/ika-rwth-aachen/acdc/wiki/Setup-JupyterLab-Coding-Environment)
*  [Setup JupyterLab Coding Environment with Google Colab](https://github.com/ika-rwth-aachen/acdc/wiki/Setup-JupyterLab-Coding-Environment-with-Google-Colab)


## Additional pages
*  [Useful tools and documentation](https://github.com/ika-rwth-aachen/acdc/wiki/External-Documentation)


# ACDC Notebook Exercises
The notebook exercises are provided in the repository [https://github.com/ika-rwth-aachen/acdc-notebooks](https://github.com/ika-rwth-aachen/acdc-notebooks). Please make sure to read the instructions how to setup the [JupyterLab Coding Environment](https://github.com/ika-rwth-aachen/acdc/wiki/Setup-JupyterLab-Coding-Environment).

### Section 1: Introduction & Robot Operating System
* Introduction to Jupyter Notebooks
* Introduction to Python, NumPy and Vectorization
* Introduction to ROS1
* ROS1 Message Visualization
* ROS1 Sensor Data Visualization
* ROS1 Unified Robot Description Format

### Section 2: Sensor Data Processing 
* Semantic Image Segmentation
* Boosting Semantic Image Segmentation
* Semantic Point Cloud Segmentation
* Boosting Point Cloud Segmentation
* Object Detection
* Point Cloud Occupancy Grid Mapping
* Camera-based Semantic Grid Mapping
* Localization

### Section 3: Object Fusion and Tracking
- No notebook exercises for this section

### Section 4: Vehicle Guidance
* Route Planning using Lanelet2

### Section 5: Connected Driving
- No notebook exercises for this section


# ACDC ROS Exercises
As ROS1 reaches End-Of-Life (EOL) within the next two years, we are slowly migrating our codebase to ROS2. We use the following badges to mark our tutorials if they use ![ROS1](https://img.shields.io/badge/ROS1-blue)  or ![ROS2](https://img.shields.io/badge/ROS2-red).


### Section 1: Introduction & Robot Operating System
*  [Exercise - ROS Setup](https://github.com/ika-rwth-aachen/acdc/wiki/Section-1-ROS-Setup) ![ROS1](https://img.shields.io/badge/ROS1-blue)
*  [Exercise - ROS Foundations](https://github.com/ika-rwth-aachen/acdc/wiki/Section-1-ROS-Foundations) ![ROS1](https://img.shields.io/badge/ROS1-blue) 
*  [Exercise - ROS GUI Tools](https://github.com/ika-rwth-aachen/acdc/wiki/Section-1-ROS-GUI-Tools) ![ROS1](https://img.shields.io/badge/ROS1-blue) 
*  [Exercise - ROS Nodes in C++](https://github.com/ika-rwth-aachen/acdc/wiki/Section-1-ROS-Nodes-in-Cpp) ![ROS1](https://img.shields.io/badge/ROS1-blue) 
*  [Exercise - ROS Bags](https://github.com/ika-rwth-aachen/acdc/wiki/Section-1-ROS-Bags) ![ROS1](https://img.shields.io/badge/ROS1-blue) 
*  [Exercise - ROS Application](https://github.com/ika-rwth-aachen/acdc/wiki/Section-1-ROS-Application) ![ROS1](https://img.shields.io/badge/ROS1-blue) 
*  [Exercise - ROS2 Outlook](https://github.com/ika-rwth-aachen/acdc/wiki/Section-1-ROS2-Outlook) ![ROS1](https://img.shields.io/badge/ROS1-blue)  ![ROS2](https://img.shields.io/badge/ROS2-red)
*  [Exercise - ROS2 Tutorial in C++](https://github.com/ika-rwth-aachen/acdc/wiki/Section-1-ROS2-Tutorial-in-Cpp) ![ROS2](https://img.shields.io/badge/ROS2-red)
*  [Challenge - Lap Time](https://github.com/ika-rwth-aachen/acdc/wiki/Section-1-Lap-Time-Challenge) ![ROS1](https://img.shields.io/badge/ROS1-blue) 

### Section 2: Sensor Data Processing 
*  [Exercise - Semantic Image Segmentation](https://github.com/ika-rwth-aachen/acdc/wiki/Section-2-Semantic-Image-Segmentation) ![ROS2](https://img.shields.io/badge/ROS2-red)
*  [Exercise - Point Cloud Segmentation](https://github.com/ika-rwth-aachen/acdc/wiki/Section-2-Semantic-Point-Cloud-Segmentation) ![ROS2](https://img.shields.io/badge/ROS2-red)
*  [Exercise - Object Detection](https://github.com/ika-rwth-aachen/acdc/wiki/Section-2-Object-Detection) ![ROS1](https://img.shields.io/badge/ROS1-blue)
*  [Exercise - Geometric Point Cloud Occupancy Grid Mapping](https://github.com/ika-rwth-aachen/acdc/wiki/Section-2-Geometric-OGM) ![ROS1](https://img.shields.io/badge/ROS1-blue)
*  [Exercise - Deep Learning-based Point Cloud Occupancy Grid Mapping](https://github.com/ika-rwth-aachen/acdc/wiki/Section-2-Deep-OGM) ![ROS1](https://img.shields.io/badge/ROS1-blue)
*  [Exercise - Camera-based Semantic Grid Mapping](https://github.com/ika-rwth-aachen/acdc/wiki/Section-2-Camera-based-Semantic-Grid-Mapping) ![ROS2](https://img.shields.io/badge/ROS2-red)
*  [Exercise - Localization](https://github.com/ika-rwth-aachen/acdc/wiki/Section-2-Localization) ![ROS2](https://img.shields.io/badge/ROS2-red)

### Section 3: Object Fusion and Tracking
*  [Exercise - Object Prediction](https://github.com/ika-rwth-aachen/acdc/wiki/Section-3-Object-Prediction) ![ROS1](https://img.shields.io/badge/ROS1-blue)
*  [Exercise - Object Association](https://github.com/ika-rwth-aachen/acdc/wiki/Section-3-Object-Association) ![ROS1](https://img.shields.io/badge/ROS1-blue)
*  [Exercise - Object Fusion](https://github.com/ika-rwth-aachen/acdc/wiki/Section-3-Object-Fusion) ![ROS1](https://img.shields.io/badge/ROS1-blue)

### Section 4: Vehicle Guidance
*  [Exercise - Trajectory Planning](https://github.com/ika-rwth-aachen/acdc/wiki/Section-4-Trajectory-Planning) ![ROS1](https://img.shields.io/badge/ROS1-blue)
*  [Exercise - Trajectory Control](https://github.com/ika-rwth-aachen/acdc/wiki/Section-4-Trajectory-Control) ![ROS1](https://img.shields.io/badge/ROS1-blue)

### Section 5: Connected Driving
*  [Exercise - Cloud-based Object Fusion](https://github.com/ika-rwth-aachen/acdc/wiki/Section-5-Cloud-Based-Object-Fusion) ![ROS1](https://img.shields.io/badge/ROS1-blue)
*  [Exercise - SPaT Processing](https://github.com/ika-rwth-aachen/acdc/wiki/Section-5-SPaT-Processing) ![ROS1](https://img.shields.io/badge/ROS1-blue)


## Exercise Solutions
Solutions for the ROS exercises and for the notebook exercises are provided in edX if you have taken the verified track.


## FAQ
Have a look at [this](https://github.com/ika-rwth-aachen/acdc/wiki/FAQ) page which is collection of common questions.

## References
Used software packages in the `acdc` repository and their license

*  [BLASFEO - BLAS For Embedded Optimization](https://github.com/giaf/blasfeo)
    ```
    BLASFEO -- BLAS For Embedded Optimization.
    Copyright (C) 2019 by Gianluca Frison.
    Developed at IMTEK (University of Freiburg) under the supervision of Moritz Diehl.
    All rights reserved.

    The 2-Clause BSD License
    ```

*  [CppAD: A Package for Differentiation of C++ Algorithms](https://github.com/coin-or/CppAD)
    ```
    CppAD: C++ Algorithmic Differentiation: Copyright (C) 2003-18 Bradley M. Bell

    CppAD is distributed under the terms of the Eclipse Public License Version 2.0.

    This Source Code may also be made available under the following
    Secondary License when the conditions for such availability set forth
    in the Eclipse Public License, Version 2.0 are satisfied:
    GNU General Public License, Version 2.0 or later.
    ```

*  [CppADCodeGen](https://github.com/joaoleal/CppADCodeGen.git)
    ```
    CppADCodeGen: C++ Algorithmic Differentiation with Source Code Generation:
      Copyright (C) 2018 Joao Leal
      Copyright (C) 2012 Ciengis

    CppADCodeGen is distributed under multiple licenses:

     - Eclipse Public License Version 1.0 (EPL1), and
     - GNU General Public License Version 3 (GPL3).

    EPL1 terms and conditions can be found in the file epl-v10.txt, while
    terms and conditions for the GPL3 can be found in the file gpl3.txt.
    ```
    
*  [Flatland](https://github.com/avidbots/flatland)
    ```
    BSD 3-Clause License
    Copyright (c) 2017, Avidbots Corp.
    All rights reserved.
    
    Flatland uses a number of open source libraries that it includes in its source tree:

        ThreadPool Copyright (c) 2012 Jakob Progsch, Václav Zeman (zlib license)
        Tweeny Copyright (c) 2016 Leonardo Guilherme de Freitas (MIT license)
        Box2d Copyright (c) 2006-2017 Erin Catto http://www.box2d.org (zlib license)
    ```

*  [High-performance interior-point-method QP solvers](https://github.com/giaf/hpipm)
    ```
    HPIPM -- High-Performance Interior Point Method.
    Copyright (C) 2019 by Gianluca Frison.
    Developed at IMTEK (University of Freiburg) under the supervision of Moritz Diehl.
    All rights reserved.

    The 2-Clause BSD License
    ```

*  [KISS-ICP](https://github.com/PRBonn/kiss-icp)
    ```
    MIT License

    Copyright (c) 2022 Ignacio Vizzo, Tiziano Guadagnino, Benedikt Mersch, Cyrill Stachniss.
    ``` 
        
*  [ROS](https://www.ros.org/)
    ```
    BSD 3-Clause License
    All rights reserved.
    ``` 
