import streamlit as st

def nums_regularity(n_str):
    # 核心逻辑完全保留你写的！
    list_output = [int(n_str)]
    list_prev = [int(i) for i in n_str]
    
    while True:
        list_curr = []
        # 百位：百 * 个
        list_curr.append(list_prev[0] * list_prev[2])
        while list_curr[0] > 9:
            k = str(list_curr[0])
            list_curr[0] = int(k[0]) + int(k[1])
            
        # 十位：百 * 十
        list_curr.append(list_prev[0] * list_prev[1])
        while list_curr[1] > 9:
            k = str(list_curr[1])
            list_curr[1] = int(k[0]) + int(k[1])
            
        # 个位：十 * 个
        list_curr.append(list_prev[1] * list_prev[2])
        while list_curr[2] > 9:
            k = str(list_curr[2])
            list_curr[2] = int(k[0]) + int(k[1])
            
        m = int(''.join([str(i) for i in list_curr]))
        
        if m in list_output:
            list_output.append(m)
            break
        list_output.append(m)
        list_prev = list_curr
    return list_output

# --- 网页界面部分 ---
st.set_page_config(page_title="数字规律探索器", page_icon="🔢")
st.title("🔢 数字规律探索器")
st.write("输入一个三位数，看看它最后会掉进哪个数字循环里！")

# 侧边栏说明
with st.sidebar:
    st.header("游戏规则")
    st.info("1. 取一个三位数\n2. 新百位 = 百 × 个\n3. 新十位 = 百 × 十\n4. 新个位 = 十 × 个\n5. 若积 > 9，则各位相加直至一位。")

# 输入框
user_input = st.text_input("请输入一个三位数（如 144）：", value="144", max_chars=3)

if st.button("开始探索"):
    if len(user_input) == 3 and user_input.isdigit():
        with st.spinner('正在计算逻辑路径...'):
            result = nums_regularity(user_input)
            
        st.success("计算完成！")
        
        # 用漂亮的箭头展示路径
        path_str = " ➔ ".join(map(str, result))
        st.markdown(f"**探索路径：**\n> {path_str}")
        
        # 特殊发现提示
        if result[-1] == result[-2]:
            st.info(f"最终收敛到了数字：{result[-1]}")
        else:
            # 找到循环节
            loop_start = result.index(result[-1])
            loop_part = result[loop_start:-1]
            st.warning(f"进入了循环圈：{' ➔ '.join(map(str, loop_part))}")
    else:
        st.error("请输入规范的三位数字哦！")

st.divider()
st.caption("Made by gzj | 基于 Python & Streamlit")