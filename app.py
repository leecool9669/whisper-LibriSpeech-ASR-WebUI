import gradio as gr


def dummy_transcribe(audio):
    """占位推理函数：不真正调用 Whisper，仅模拟输出。"""
    return "这是针对 LibriSpeech 场景的 Whisper-medium WebUI 示例转写结果，用于界面展示，不执行真实模型推理。"


def build_interface():
    with gr.Blocks(title="Whisper-medium LibriSpeech ASR WebUI") as demo:
        gr.Markdown("""# Whisper-medium LibriSpeech ASR WebUI\n\n本界面以 LibriSpeech 英语朗读语料为典型场景，演示 Whisper-medium 在长篇朗读文本识别任务中的交互流程。""")
        with gr.Row():
            with gr.Column(scale=2):
                audio_in = gr.Audio(sources=["upload", "microphone"], type="filepath", label="语音输入（LibriSpeech 风格）")
                lang = gr.Dropdown([
                    "英语 English",
                    "自动检测",
                ], value="英语 English", label="语种/任务选择")
                run_btn = gr.Button("开始转写（LibriSpeech 基准）")
            with gr.Column(scale=3):
                text_out = gr.Textbox(label="文本输出", lines=8)
                gr.Markdown("""示例界面仅用于验证 LibriSpeech 实验场景下的 WebUI 交互逻辑。""")

        run_btn.click(fn=dummy_transcribe, inputs=audio_in, outputs=text_out)
    return demo


if __name__ == "__main__":
    demo = build_interface()
    demo.launch()
