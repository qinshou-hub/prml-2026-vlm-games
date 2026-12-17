# 选题2实验文件

最终模型为阶段B直接答案模型。课程论文已由组员提供并加入本目录report.pdf。

## 文件说明

- model/：完整合并HF权重，非LoRA适配器；model-sha256.json记录逐文件SHA256。
- code/project/：项目数据处理、训练、审计、诊断和汇总代码。
- code/course/：实际使用的课程生成器、测试数据与未改动官方评测代码。
- data/：实际训练和验证数据快照、图像、状态、划分记录。
- evaluation/final/：三个冻结模型的官方预测、评分、完成标记及汇总。
- evidence/：训练指标、日志、质量审计、冻结模型身份等原始证据。
- requirements-lock.txt：实际评测环境pip freeze记录；course-commit.txt：课程代码版本。
- prepare_reproduction.py：在新的Linux目录组织原项目结构并重写本项目路径。

详细实验经过见同级交付的《论文写作交接材料.docx》。准备提交时，将本目录整体作为实验附件，课程论文见根目录report.pdf。不要提交私钥、账号密码或平台凭证。本目录不包含这些文件。

## 先做完整性检查

在本目录运行：

```python
import json, hashlib
from pathlib import Path
root=Path('.')
for name,expected in json.loads((root/'model-sha256.json').read_text()).items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==expected, name
print('MODEL_HASHES_OK')
```

## 重跑官方评测（Linux，单张4090）

使用Python 3.12与CUDA兼容环境。优先匹配requirements-lock.txt中的torch、transformers、ms-swift、vllm、peft等版本。该清单记录当时环境，不保证任意平台一条pip命令均可成功。原实例环境如仍保留，可直接使用其env/bin/python。

```bash
export SUBMISSION=/absolute/path/to/submission
export PATH=/path/to/compatible/env/bin:$PATH
cd "$SUBMISSION/code/course"
python evaluate.py --model "$SUBMISSION/model" --games sokoban maze snake --batch-size 4 --max-num-seqs 4 --output-dir /absolute/path/to/NEW-evaluation --run-name stage-b
```

必须使用新的输出目录，避免覆盖原始证据。沿用官方默认temperature=0、max_tokens=4096，不改提示和评分逻辑。原正式运行使用的冻结目录basename为Qwen2.5-VL-3B-Instruct；model/内保留显式model_type/template元数据。如更换框架，须确认仍应用Qwen多模态聊天模板。

## 复现训练（使用交付的实际数据）

```bash
python prepare_reproduction.py --workspace /absolute/path/to/NEW-workspace
cd /absolute/path/to/NEW-workspace
# 在此创建env/，安装兼容依赖。
# 从官方来源提供未经本项目训练的基座到models/Qwen2.5-VL-3B-Instruct。
export PATH="$PWD/env/bin:$PATH"
python code/stage_b_train.py --mode answer
```

该入口直接使用交付数据训练2221步，从基座初始化。请勿把最终阶段B权重伪装成基座再训练。训练后模型在outputs/stage-b/direct-answer/merged-model。首轮运行code/first_round_train.py --mode answer或--mode analysis；阶段A运行code/stage_a_train.py --mode analysis。按原工作流需要的准备数据已一并交付。

若要重新生成阶段B而非使用快照，参见run-stage-b.sh和stage_b_data.py、stage_b_audit.py。Sokoban固定种子20261216；Maze未记录固定生成种子，不能承诺从零生成字节一致的数据。已有生成数据、split和训练输入应作为主复现路径。

原shell包含诊断、下载、试训和完整阶段流程，不能不看内容就全部执行；run-final-evaluation.sh依赖冻结对照模型目录，正式包仅附最终模型，重跑三个模型还需原始基座及首轮权重。原汇总脚本沿用原运行路径，准备工具会将其改到新工作区；不要在原始证据目录里直接写入新实验结果。

## 结果口径与限制

官方域内共1007题，阶段B722题正确71.70%；Snake77/500，15.40%。原始分析与清理分析仅有自建域内验证消融，不能宣称它们有官方Snake成绩。正式测试不能用于后续调参或挑选模型。

已经有真实运行证据和合并模型；本次整理未在全新机器重新训练一遍。结构与哈希校验不等于全流程从零复现。
