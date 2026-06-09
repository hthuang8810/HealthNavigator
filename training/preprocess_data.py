import json
import os
import re


def load_json_data(input_file):
    """读取标准或非标准JSON数据"""
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"输入文件不存在: {input_file}")

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read().strip()

    # 尝试解析为标准JSON
    try:
        data = json.loads(content)
        return data if isinstance(data, list) else [data]
    except json.JSONDecodeError:
        # 处理非标准JSON（多个独立对象）
        json_objects = re.findall(r'\{.*?\}', content, re.DOTALL)
        parsed_data = []
        for obj_str in json_objects:
            try:
                parsed_data.append(json.loads(obj_str))
            except json.JSONDecodeError:
                continue
        return parsed_data


def convert_to_qa_format(input_file, output_file=None):
    """转换数据为{"question": "...", "answer": "..."}格式"""
    # 加载数据
    raw_data = load_json_data(input_file)
    if not raw_data:
        raise ValueError("未解析到有效数据")

    # 转换处理
    qa_list = []
    for idx, item in enumerate(raw_data, 1):
        # 提取data字段
        data = item.get("data", [])
        if len(data) != 2:
            print(f"警告: 第{idx}条数据格式错误，跳过")
            continue

        # 提取问题和答案（去除前缀）
        query = data[0].strip().lstrip("问：").strip()
        response = data[1].strip().lstrip("答：").strip()

        if query and response:
            qa_list.append({
                "query": query,
                "response": response
            })
        else:
            print(f"警告: 第{idx}条数据内容为空，跳过")

    # 输出处理
    if not qa_list:
        raise ValueError("未生成有效QA数据")

    if not output_file:
        dir_name, file_name = os.path.split(input_file)
        name, ext = os.path.splitext(file_name)
        output_file = os.path.join(dir_name, f"{name}_qa{ext}")

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(qa_list, f, ensure_ascii=False, indent=2)

    print(f"转换完成，生成{len(qa_list)}条数据")
    print(f"输出文件: {output_file}")


if __name__ == "__main__":
    # 请替换为你的文件路径
    INPUT_FILE = "LLaMA-Factory-main/data/data1.json"
    OUTPUT_FILE = "LLaMA-Factory-main/data/My_data1.json"

    try:
        convert_to_qa_format(INPUT_FILE, OUTPUT_FILE)
    except Exception as e:
        print(f"处理失败: {str(e)}")
