# PRML 2026 多模态游戏推理实验

Qwen2.5-VL-3B-Instruct在Sokoban、Maze上的监督微调与Snake域外泛化分析。

## 内容

- `code/`：数据构建、训练、审计及官方评测代码。
- `data/`：实际训练与验证快照、图像和状态，禁止将Snake测试题用于训练或调参。
- `evaluation/`：正式测试与验证消融的逐题输出和汇总。
- `evidence/`：训练指标、历史、日志及数据校验记录。
- `论文写作交接材料.docx`：详细中文交接材料，供论文作者参考。
- `README_提交与复现.md`、`prepare_reproduction.py`：复现说明与路径迁移工具。

课程论文已由组员提供，见 [report.pdf](report.pdf)。

## 最终模型

完整合并权重单独存放于本仓库的Release `model-stage-b-v1`，不进入Git历史。仓库现为公开，模型附件发布后可公开下载。Release附件为1,000,000,000字节以内的model.tar.part分卷及model-parts.json，包含全部模型资产而非仅LoRA。

在GitHub CLI登录后，在本仓库根目录执行：

```bash
gh release download model-stage-b-v1 --repo qinshou-hub/prml-2026-vlm-games --pattern "model.tar.part*" --pattern "model-parts.json" --dir model-download
python restore_model.py --assets model-download
```

还原脚本校验每个分卷SHA256，然后校验model-sha256.json中全部模型文件。需预留约16GB磁盘空间，临时归档在还原成功后删除。

## 官方结果

阶段B：Sokoban 330/503（65.61%），Maze 392/504（77.78%），域内合计722/1007（71.70%），Snake 77/500（15.40%）。分母、验证消融和结论局限详见Word及evaluation/final/comparison.csv。

代码来源为课程OpenMOSS/FDU-PRML-2026Fall，commit见course-commit.txt。保留原始来源和既有许可，不擅自为第三方课程材料或基座权重重新授权。
