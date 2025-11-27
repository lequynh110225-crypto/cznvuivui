import streamlit as st

# --- 1. BUSINESS LOGIC (Giữ nguyên logic cũ) ---
class ChaosLogic:
    TIER_CAPS = {
        1: 30, 2: 40, 3: 50, 4: 60, 5: 70, 6: 80, 7: 90, 
        8: 100, 9: 110, 10: 120, 11: 130, 12: 140, 13: 150
    }
    COST_NEUTRAL = 20
    COST_MONSTER = 80
    COST_DIVINE_EPIPHANY = 20
    COST_CONVERSION = 10
    COST_FORBIDDEN = 20
    COST_BASE_REMOVE_PENALTY = 20

    @staticmethod
    def calculate_progressive_cost(count):
        if count <= 0: return 0
        total_cost = 0
        for i in range(1, count + 1):
            if i == 1: current_step_cost = 0
            elif i == 2: current_step_cost = 10
            else: current_step_cost = 10 + (i-2)*20
            total_cost += current_step_cost
        return total_cost

    def calculate_total(self, data):
        total = 0
        total += data.get('neutral', 0) * self.COST_NEUTRAL
        total += data.get('monster', 0) * self.COST_MONSTER
        total += data.get('forbidden', 0) * self.COST_FORBIDDEN
        total += data.get('divine_epiphany', 0) * self.COST_DIVINE_EPIPHANY
        total += data.get('conversion', 0) * self.COST_CONVERSION
        total += self.calculate_progressive_cost(data.get('duplication', 0))
        
        total_removals = data.get('removal', 0)
        base_removals = data.get('base_removal_penalty', 0)
        total += self.calculate_progressive_cost(total_removals)
        total += base_removals * self.COST_BASE_REMOVE_PENALTY
        return total
    
    def get_cap(self, tier):
        return self.TIER_CAPS.get(tier, 0)

# --- 2. STREAMLIT UI (Giao diện Web) ---
def main():
    # Cấu hình trang
    st.set_page_config(page_title="CZN Calculator", page_icon="🎮")
    
    st.title("Save Data Calculator")
    st.header("Version: Quỳnh búp bê")
    
    logic = ChaosLogic()

    # Nhập Tier
    st.subheader("1. Tier Info")
    tier = st.number_input("Current Tier (1-13)", min_value=1, max_value=13, value=1)
    
    # Nhập thẻ bài
    st.subheader("2. Cards Cost")
    col1, col2 = st.columns(2)
    with col1:
        neutral = st.number_input("Neutral (20pts)", min_value=0, value=0)
        forbidden = st.number_input("Forbidden (20pts)", min_value=0, value=0)
    with col2:
        monster = st.number_input("Monster (80pts)", min_value=0, value=0)

    # Nhập hành động
    st.subheader("3. Modifiers & Actions")
    divine = st.number_input("Divine Epiphanies (+20pts)", min_value=0, value=0)
    
    col3, col4 = st.columns(2)
    with col3:
        conversion = st.number_input("Conversions (10pts)", min_value=0, value=0)
        duplication = st.number_input("Duplications", min_value=0, value=0)
    with col4:
        removal = st.number_input("Total Removals", min_value=0, value=0)
        base_removal = st.number_input("↳ Base Cards Removed", min_value=0, value=0)

    # Nút tính toán
    st.markdown("---")
    if st.button("CALCULATE SAVE DATA", type="primary", use_container_width=True):
        # Kiểm tra logic
        if base_removal > removal:
            st.error("⚠️ Lỗi Logic: Số thẻ Base bị xóa không thể lớn hơn Tổng số thẻ bị xóa!")
        else:
            # Gom dữ liệu
            data = {
                'tier': tier, 'neutral': neutral, 'monster': monster,
                'forbidden': forbidden, 'divine_epiphany': divine,
                'conversion': conversion, 'duplication': duplication,
                'removal': removal, 'base_removal_penalty': base_removal
            }
            
            # Tính toán
            total = logic.calculate_total(data)
            cap = logic.get_cap(tier)
            
            # Hiển thị kết quả
            st.markdown(f"### Result: {total} / {cap}")
            
            if total <= cap:
                st.success("✅ SAFE! Bạn có thể lưu game.")
                st.balloons() # Hiệu ứng bóng bay chúc mừng
            else:
                diff = total - cap
                st.error(f"❌ OVERLOAD! Vượt quá {diff} điểm.")

    # Mẹo
    with st.expander("ℹ️ Xem mẹo Quick Save"):
        st.write("""
        - Duplication đầu tiên: Miễn phí.
        - Removal đầu tiên: Miễn phí (trừ thẻ Base).
        - Mẹo: Convert thẻ Base rồi hãy Remove để tránh phạt +20 điểm.
        - Monster tốn tới 80 điểm, hãy cân nhắc!
        """)

if __name__ == "__main__":
    main()