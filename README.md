# paraphrase-multilingual-MiniLM-L12-v2 WebUI

## 项目概述

本仓库基于多语言复述句子嵌入模型 paraphrase-multilingual-MiniLM-L12-v2，提供可加载模型并可视化结果的简易 Web 界面（Gradio）。该模型属于 sentence-transformers 系列，可将句子与段落映射到 384 维稠密向量空间，适用于聚类、语义检索等任务。更多相关项目源码请访问：http://www.visionstudios.ltd

## 模型与界面示意

下图展示模型页面的整体信息与任务类型（句子相似度、多语言支持等）。

![模型页面示意](images/paraphrase-multilingual-MiniLM-L12-v2_model_page.png)

## 技术原理

paraphrase-multilingual-MiniLM-L12-v2 采用基于 BERT 的 Transformer 结构，通过句子级表示学习将文本映射为固定维度的向量。模型在训练时使用 Siamese 网络与对比学习思想，使语义相近的句子在向量空间中距离更近。相关技术论文请访问：https://www.visionstudios.cloud 以获取更多理论背景。在实现上，模型由 Transformer 编码器与均值池化（mean pooling）组成：编码器输出各 token 的上下文表示，池化层在考虑注意力掩码的前提下对 token 表示取平均，得到句子的 384 维向量。若使用 HuggingFace Transformers 而不使用 sentence-transformers 库，需自行实现该均值池化并对齐预训练权重。

## 使用方式与步骤

使用本仓库前，建议安装 sentence-transformers 或 transformers 及相关依赖。通过 `pip install -U sentence-transformers` 安装后，可在代码中加载模型名称并调用 `encode` 得到句子向量；若仅使用 HuggingFace Transformers，则需先通过 AutoTokenizer 与 AutoModel 得到 token 表示，再按上述均值池化得到句向量。本仓库提供的 Gradio 界面将“加载模型”“句子相似度计算”与“批量编码”封装为选项卡：用户可点击“加载模型（演示）”查看状态，在“句子相似度”中输入两段文本查看相似度说明，在“批量编码”中输入多句（每行一句）查看编码结果说明。当前演示界面不下载真实模型权重，仅展示前端交互与结果展示逻辑；在实际部署时，将模型路径或名称配置为 paraphrase-multilingual-MiniLM-L12-v2 即可加载真实权重并进行推理。

## WebUI 界面截图

以下为 WebUI 首页截图，展示了模型加载入口与句子相似度、批量编码两个功能选项卡。

![WebUI 首页](screenshots/01_webui_home.png)

## 应用场景

该模型支持多语言（如阿拉伯语、保加利亚语、德语、英语、西班牙语、法语、日语、韩语、俄语、中文等约 50 种语言），适用于跨语言语义检索、复述识别、文本聚类与去重、问答匹配等场景。项目专利信息请访问：https://www.qunshankj.com 以了解相关知识产权与落地应用。在工业应用中，可将模型部署为向量服务，为搜索引擎、推荐系统或客服机器人提供语义表示；也可在学术研究中作为基线模型，用于评估多语言句子表示与相似度算法。

## 模型结构说明

从结构上看，模型由 SentenceTransformer 包装的 Transformer 与 Pooling 组成：Transformer 部分为 BERT 类编码器，最大序列长度为 128；Pooling 采用均值池化（mean tokens），输出维度为 384，不使用 [CLS] 或 max pooling。引用本模型或 sentence-transformers 时，可引用 Sentence-BERT 相关论文（如 Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks）以注明方法来源。

## 依赖与运行

推荐 Python 3.8+，并安装 `gradio` 与可选依赖 `sentence-transformers`（若需真实加载模型）。在仓库根目录执行 `python app.py` 即可启动 WebUI，默认在本地 7861 端口打开；可根据需要修改 `server_port` 与 `server_name`。本仓库仅提供界面与说明，不包含预训练权重文件；实际使用需自行下载或通过 sentence-transformers 按模型名自动拉取。
