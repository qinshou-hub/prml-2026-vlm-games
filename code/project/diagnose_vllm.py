import argparse,json
from pathlib import Path
from swift.infer_engine import VllmEngine,InferRequest,RequestConfig
def main():
    r=Path('/root/autodl-tmp/prml-final');p=argparse.ArgumentParser();p.add_argument('variant',choices=['base','merged']);a=p.parse_args()
    model=r/'models/Qwen2.5-VL-3B-Instruct' if a.variant=='base' else r/'outputs/pilot-analysis-lora/merged-model'
    row=json.loads((r/'data/pilot/prepared/validation_analysis.jsonl').read_text().splitlines()[0])
    engine=VllmEngine(str(model),model_type='qwen2_5_vl',gpu_memory_utilization=0.9,tensor_parallel_size=1,max_model_len=8192,limit_mm_per_prompt={'image':1},seed=0,max_num_seqs=2)
    req=InferRequest(messages=[row['messages'][0]],images=row['images'])
    response=engine.infer([req],RequestConfig(max_tokens=48,temperature=0,top_p=1,top_k=-1,repetition_penalty=1,presence_penalty=0,seed=0,stream=False))
    data=[v.model_dump() if hasattr(v,'model_dump') else str(v) for v in response]
    (r/'outputs'/f'diagnose-vllm-{a.variant}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2,default=str))
    print('VLLM_DIAGNOSTIC_COMPLETE',a.variant,json.dumps(data,ensure_ascii=False,default=str),flush=True)

if __name__ == '__main__':
    main()
