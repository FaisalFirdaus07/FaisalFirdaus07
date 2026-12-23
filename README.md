<p align="center">
  <img src="assets/header.svg" width="100%" alt="Faisal Firdaus: Health AI, medical image analysis, 3D design and embedded systems" />
</p>

<p align="center">
  <a href="https://huggingface.co/FriestaWeruya"><img src="https://img.shields.io/badge/Hugging_Face-FriestaWeruya-ff2a6d?style=for-the-badge&logo=huggingface&logoColor=white&labelColor=0a0420" alt="Hugging Face: FriestaWeruya" /></a>
  <a href="https://www.linkedin.com/in/faisal-firdaus"><img src="https://img.shields.io/badge/LinkedIn-faisal--firdaus-05d9e8?style=for-the-badge&labelColor=0a0420" alt="LinkedIn: faisal-firdaus" /></a>
  <img src="https://img.shields.io/badge/Based_in-Dijon,_France-7b2ff7?style=for-the-badge&labelColor=0a0420" alt="Based in Dijon, France" />
</p>

<img src="assets/divider.svg" width="100%" alt="" />

### `> ABOUT`

I come from **Gunadarma University, Indonesia**, and I am now in the double-degree M2 Health AI programme at Université Bourgogne Europe in Dijon, France. Before that I worked as a lab engineer in embedded systems.

I build AI that works as a **second opinion** for clinicians. I train and test deep learning models on medical images, such as liver tumours on MRI and tuberculosis on chest X-rays, and package them so a doctor can run a case through the model and compare its answer with their own reading. The model points out what it sees; the clinician makes the decision.

<table>
  <tr>
    <td width="33%" valign="top"><code>01 // TRAIN</code><br /><b>Train on real cases.</b> 3D U-Net on liver MRI; ConvNeXt V2 on chest X-rays, checked with 5-fold cross-validation.</td>
    <td width="33%" valign="top"><code>02 // CHECK</code><br /><b>Do not miss the disease.</b> Recall on the disease class comes first: 119 of 120 TB cases caught on the test set.</td>
    <td width="33%" valign="top"><code>03 // HAND OVER</code><br /><b>Let the doctor compare.</b> Command-line tools, Docker images and Gradio demos that run on an ordinary CPU.</td>
  </tr>
</table>

<sub>Research and coursework projects; none of them is a certified medical device.</sub>

<img src="assets/divider.svg" width="100%" alt="" />

### `> PROJECTS`

<table>
  <tr>
    <td width="50%" valign="top">
      <code>P-01 // MRI</code> <sub>GROUP, ONGOING</sub><br />
      <a href="https://github.com/FaisalFirdaus07/Atlas-liver-tumour-segmentation"><b>3D liver and tumour segmentation</b></a><br />
      ATLAS challenge (MICCAI 2023): 3D U-Net with 16.6 M parameters on 60 contrast MRI volumes, scored with the nine official metrics.<br />
      <sub>PyTorch · Docker · Bash</sub>
    </td>
    <td width="50%" valign="top">
      <code>P-02 // X-RAY</code> <sub>LEAD AI ENGINEER</sub><br />
      <a href="https://huggingface.co/spaces/FriestaWeruya/Tuberculosis_Detection/tree/main"><b>Tuberculosis on chest X-rays</b></a><br />
      Second-opinion model, ConvNeXt V2 + CBAM on TBX11K: accuracy 98.3 % and macro AUC-ROC 0.9975 in 5-fold CV on a balanced 3,600-image subset.<br />
      <sub>PyTorch · ONNX · Gradio</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <code>P-03 // TEM</code> <sub>GROUP PROJECT</sub><br />
      <a href="https://github.com/FaisalFirdaus07/Tem-nanoparticle-segmentation"><b>Nanoparticles in TEM images</b></a><br />
      Classical image-processing pipeline, no machine learning: mean DICE 0.658 on 136 images.<br />
      <sub>OpenCV · scikit-image · GitHub Actions</sub>
    </td>
    <td width="50%" valign="top">
      <code>P-04 // GRAPH</code> <sub>GROUP OF 4</sub><br />
      <a href="https://github.com/AlzGraph-Research/Graph-Based-Multi-Agent-System-for-Alzheimer-s-Desease"><b>AlzGraph</b></a><br />
      LLM agents build an Alzheimer's knowledge graph. My part: PubMed retrieval through synonyms and MeSH terms.<br />
      <sub>LangGraph · FastAPI · React</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <code>P-05 // LLM</code> <sub>PERSONAL</sub><br />
      <a href="https://huggingface.co/spaces/FriestaWeruya/light-qa-api"><b>Light QA API</b></a><br />
      Question answering with MiniLM retrieval and Qwen2.5-1.5B, served from Hugging Face Spaces.<br />
      <sub>FastAPI · Docker</sub>
    </td>
    <td width="50%" valign="top">
      <code>P-06 // IOT</code> <sub>GUNADARMA</sub><br />
      <a href="https://github.com/FaisalFirdaus07/Location-System"><b>Location tracking</b></a><br />
      ESP32 with IMU and GNSS; a BiLSTM with attention and a Kalman filter fuse the two signals.<br />
      <sub>FreeRTOS · PyTorch</sub>
    </td>
  </tr>
</table>

<img src="assets/divider.svg" width="100%" alt="" />

<p align="center">
  <img src="assets/toolkit.svg" width="100%" alt="Toolkit. Deep learning: Python, PyTorch, TensorFlow, Keras, nnU-Net v2, timm, PyTorch Geometric, ONNX. Classical ML: scikit-learn, XGBoost, LightGBM, CatBoost, Optuna. Data: MySQL, Redis, pandas, NumPy, SciPy, Matplotlib, seaborn, NetworkX. Medical imaging: OpenCV, MATLAB, SimpleITK, scikit-image, pydicom, nibabel, MedPy. LLM and agents: LangGraph, Ollama, sentence-transformers, Qwen2.5, MiniLM. Web: HTML, CSS, React, TypeScript, Tailwind CSS, Vite, FastAPI, Flask, Streamlit, Gradio. DevOps: Docker, Linux, GitHub Actions, Git, GitLab, Bash, PowerShell, Docker Compose, Hugging Face Spaces, GPU over SSH. Embedded and design: C, C++, Arduino, Raspberry Pi, Firebase, Blender, ESP32, FreeRTOS, KiCad, MAX30102." />
</p>

### `> ACTIVITY`

<p align="center">
  <img src="assets/contrib3d.svg" width="100%" alt="3D chart of my GitHub contributions over the last 30 weeks" />
</p>

<img src="assets/divider.svg" width="100%" alt="" />
