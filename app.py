import streamlit as st

from heap import (
    generate_random_array,
    process_manual_input,
    heap_sort,
    verify_sorting
)

from tree_viz import (
    draw_heap_tree,
    draw_array_strip,
    infer_state
)


# 1. Page Config

st.set_page_config(
    page_title="Heap Visualization ",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# 2. Custom CSS

st.markdown("""
<style>

html {
    background: #11111B !important;
}

body {
    background: #11111B !important;
}

.stApp {
    background: #11111B !important;
}                       
            
/* --------------------------------
   FONT
-------------------------------- */

@import url(
    'https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap'
);

html, body, [class*="st-"] {
    font-family: 'Manrope', sans-serif !important;
}


/* --------------------------------
   OUTER BACKGROUND
-------------------------------- */

.stApp {
    background: #11111B !important;
}

/* Remove unnecessary Streamlit elements */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}


/* --------------------------------
   APPLICATION FRAME
-------------------------------- */

.st-key-app_frame {
    max-width: 900px !important;
    width: 95% !important;

    margin: 35px auto !important;

    background: #FFF16A !important;

    border: 4px solid #6252F5 !important;
    border-radius: 24px !important;

    padding: 38px 42px !important;

    box-shadow:
        0 0 0 8px rgba(98, 82, 245, 0.12),
        0 20px 60px rgba(0, 0, 0, 0.35);

    box-sizing: border-box;
}


/* --------------------------------
   GENERAL TEXT
-------------------------------- */

.st-key-app_frame h1,
.st-key-app_frame h2,
.st-key-app_frame h3,
.st-key-app_frame p,
.st-key-app_frame label,
.st-key-app_frame strong {
    color: #17172E;
}

.st-key-app_frame h1 {
    font-size: 42px !important;
    font-weight: 800 !important;
    letter-spacing: -2px !important;
}

.st-key-app_frame h2 {
    font-size: 25px !important;
    font-weight: 800 !important;
}

.st-key-app_frame h3 {
    font-size: 20px !important;
    font-weight: 800 !important;
}


/* --------------------------------
   CAPTIONS
-------------------------------- */

.st-key-app_frame [data-testid="stCaptionContainer"] p {
    color: #625D78 !important;
    font-size: 11px !important;
    font-weight: 800 !important;
    letter-spacing: 2px !important;
    text-transform: uppercase;
}


/* --------------------------------
   DIVIDERS
-------------------------------- */

.st-key-app_frame hr {
    border-color: rgba(23, 23, 46, 0.20);
}


/* --------------------------------
   INPUT FIELDS
-------------------------------- */

.st-key-app_frame .stTextInput input,
.st-key-app_frame .stNumberInput input {
    background: #FFFFFF !important;
    color: #17172E !important;

    border: 1px solid #DEDCE8 !important;
    border-radius: 10px !important;

    font-family: 'Manrope', sans-serif !important;
}

.st-key-app_frame [data-testid="stWidgetLabel"] p {
    color: #17172E !important;
    font-weight: 700 !important;
}


/* --------------------------------
   RADIO BUTTONS
-------------------------------- */

.st-key-app_frame .stRadio label {
    color: #17172E !important;
    font-weight: 700 !important;
}


/* --------------------------------
   BUTTONS
-------------------------------- */

.st-key-app_frame .stButton > button {
    background: #6252F5 !important;
    color: #FFFFFF !important;

    border: none !important;
    border-radius: 30px !important;

    padding: 11px 20px !important;

    font-family: 'Manrope', sans-serif !important;
    font-weight: 800 !important;

    transition: all 0.2s ease;
}

.st-key-app_frame .stButton > button:hover {
    background: #4938D9 !important;
    color: #FFFFFF !important;

    transform: translateY(-2px);
}

.st-key-app_frame .stButton > button:disabled {
    background: #C8C4DD !important;
    color: #77738A !important;
    transform: none;
}


/* --------------------------------
   WHITE CONTENT CARDS
-------------------------------- */

.st-key-app_frame [data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF !important;

    border: 1px solid #E5E2F0 !important;
    border-radius: 15px !important;

    padding: 18px !important;

    color: #17172E !important;
}

.st-key-app_frame [data-testid="stVerticalBlockBorderWrapper"] p,
.st-key-app_frame [data-testid="stVerticalBlockBorderWrapper"] strong {
    color: #17172E !important;
}


/* --------------------------------
   PROGRESS BAR
-------------------------------- */

.st-key-app_frame .stProgress > div > div > div {
    background: #6252F5 !important;
}


/* --------------------------------
   METRIC CARDS
-------------------------------- */

.st-key-app_frame [data-testid="stMetric"] {
    background: #FFFFFF !important;

    border: 1px solid #E5E2F0;
    border-radius: 12px;

    padding: 16px;
}

.st-key-app_frame [data-testid="stMetricLabel"] {
    color: #77738A !important;
}

.st-key-app_frame [data-testid="stMetricValue"] {
    color: #6252F5 !important;
    font-weight: 800 !important;
}
/* --------------------------------
   METRIC CARDS — FULL CENTER
-------------------------------- */

.st-key-app_frame [data-testid="stMetric"] {
    text-align: center !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
}

/* Label (judul) */
.st-key-app_frame [data-testid="stMetricLabel"] {
    width: 100% !important;
    display: flex !important;
    justify-content: center !important;
    text-align: center !important;
}

.st-key-app_frame [data-testid="stMetricLabel"] > div,
.st-key-app_frame [data-testid="stMetricLabel"] p {
    width: 100% !important;
    text-align: center !important;
    justify-content: center !important;
    display: flex !important;
    justify-content: center !important;
}

/* Value (angka) */
.st-key-app_frame [data-testid="stMetricValue"] {
    width: 100% !important;
    display: flex !important;
    justify-content: center !important;
    text-align: center !important;
}

.st-key-app_frame [data-testid="stMetricValue"] > div {
    width: 100% !important;
    text-align: center !important;
    justify-content: center !important;
    display: flex !important;
    justify-content: center !important;
}


/* --------------------------------
   ALERTS
-------------------------------- */

.st-key-app_frame [data-testid="stAlert"] {
    border-radius: 12px;
}


/* --------------------------------
   RESPONSIVE DESIGN
-------------------------------- */

@media (max-width: 700px) {

    .st-key-app_frame {
        width: 96% !important;
        margin: 12px auto !important;

        padding: 22px 16px !important;

        border-width: 3px !important;
        border-radius: 18px !important;
    }

    .st-key-app_frame h1 {
        font-size: 32px !important;
    }

    .st-key-app_frame h2 {
        font-size: 22px !important;
    }
    /* --------------------------------
       CENTER GRAPHVIZ TREE
    -------------------------------- */
    .st-key-app_frame [data-testid="stGraphvizChart"] {
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
    }
    .st-key-app_frame [data-testid="stGraphvizChart"] svg {
        max-width: 100% !important;
        height: auto !important;
    }
}

</style>
""", unsafe_allow_html=True)


# 3. Session State

if "array" not in st.session_state:
    st.session_state.array = None

if "steps" not in st.session_state:
    st.session_state.steps = None

if "current_step" not in st.session_state:
    st.session_state.current_step = 0

if "sorted_array" not in st.session_state:
    st.session_state.sorted_array = None


# 4. Application Frame

with st.container(key="app_frame"):


    # 5. Header

    st.caption("DATA STRUCTURES")

    st.title("Heap-Sort Visualization")

    st.markdown(
        "An interactive platform to understand "
        "the Max-Heap sorting algorithm."
    )

    st.divider()


    # 6. Input Config

    st.caption("01 / INPUT CONFIGURATION")

    st.header("Prepare Your Array")

    input_mode = st.radio(
        "Choose your input method",
        ["Random Array", "Manual Input"],
        horizontal=True
    )


    # Random Array

    if input_mode == "Random Array":

        array_size = st.number_input(
            "Number of elements",
            min_value=2,
            max_value=20,
            value=7,
            step=1
        )

        if st.button(
            "Generate Array",
            use_container_width=True
        ):

            st.session_state.array = generate_random_array(
                int(array_size)
            )

            st.session_state.steps = None
            st.session_state.sorted_array = None
            st.session_state.current_step = 0


    # Manual Input

    else:

        manual_input = st.text_input(
            "Enter numbers separated by commas",
            placeholder="45, 20, 80, 10, 60"
        )

        if st.button(
            "Use Manual Input",
            use_container_width=True
        ):

            try:

                numbers = process_manual_input(manual_input)

                if len(numbers) < 2:

                    st.error(
                        "Please enter at least two numbers."
                    )

                elif len(numbers) > 20:

                    st.error(
                        "Please enter no more than 20 numbers."
                    )

                else:

                    st.session_state.array = numbers
                    st.session_state.steps = None
                    st.session_state.sorted_array = None
                    st.session_state.current_step = 0

            except ValueError as e:

                st.error(str(e))


    # 7. Input Array

    if st.session_state.array is not None:

        st.divider()

        st.caption("YOUR INPUT DATA")

        with st.container(border=True):

            st.write("**Original Array**")

            array_text = "   ".join(
                f"`{number}`"
                for number in st.session_state.array
            )

            st.markdown(array_text)

            st.caption(
                f"{len(st.session_state.array)} ELEMENTS"
            )


        if st.button(
            "Start Heap Sort",
            type="primary",
            use_container_width=True
        ):

            sorted_array, steps = heap_sort(
                st.session_state.array
            )

            st.session_state.sorted_array = sorted_array
            st.session_state.steps = steps
            st.session_state.current_step = 0


    # 8. Visualization

    if st.session_state.steps is not None:

        steps = st.session_state.steps
        total_steps = len(steps)

        st.divider()

        st.caption("02 / ALGORITHM EXECUTION")

        st.header("Heap Sort Visualization")


        # Step Navigation

        if total_steps == 0:

            st.info(
                "No sorting operations were recorded."
            )

        else:

            current = st.session_state.current_step

            step = steps[current]


            # Binary Tree Visualization

            with st.container(border=True):

                st.write("**Binary Tree Visualization**")

                st.caption(
                    "Interactive Max-Heap visualization"
                )

                _prev_array = (
                    steps[current - 1]["array"]
                    if current > 0 else None
                )

                viz = infer_state(step, _prev_array, total_steps)

                # Tree
                _left, _center, _right = st.columns([1, 2, 1])

                with _center:
                    draw_heap_tree(
                        array=viz["array"],
                        heap_size=viz["heap_size"],
                        highlight_indices=viz["highlight_indices"],
                        action=viz["action"],
                    )

                draw_array_strip(
                    array=viz["array"],
                    heap_size=viz["heap_size"],
                    highlight_indices=viz["highlight_indices"],
                )


            # Progress

            st.write("**Execution Progress**")

            progress_col, number_col = st.columns([3, 1])

            with progress_col:

                st.progress(
                    (current + 1) / total_steps
                )

            with number_col:

                st.write(
                    f"**{current + 1} / {total_steps}**"
                )


            # Current Operation

            with st.container(border=True):

                st.caption("CURRENT OPERATION")

                st.subheader(step["action"])

                st.write(step["explanation"])

                st.divider()

                st.write("**Current Array**")

                current_array_text = "   ".join(
                    f"`{number}`"
                    for number in step["array"]
                )

                st.markdown(current_array_text)


            # Previous and Next Buttons

            previous_col, next_col = st.columns(2)

            with previous_col:

                if st.button(
                    "← Previous",
                    disabled=(current == 0),
                    use_container_width=True
                ):

                    st.session_state.current_step -= 1

                    st.rerun()


            with next_col:

                if st.button(
                    "Next →",
                    disabled=(current == total_steps - 1),
                    use_container_width=True
                ):

                    st.session_state.current_step += 1

                    st.rerun()


            # Finish Button

            if st.button(
                "Finish Sorting",
                use_container_width=True
            ):

                st.session_state.current_step = total_steps - 1

                st.rerun()

    # 9. Final Results

    if (
        st.session_state.steps is not None
        and (
            len(st.session_state.steps) == 0
            or st.session_state.current_step
            == len(st.session_state.steps) - 1
        )
    ):

        st.divider()

        st.caption("03 / COMPLETION")

        st.header("Sorting Results")


        # Final Sorted Array

        with st.container(border=True):

            st.write("**Final Sorted Array**")

            final_array_text = "   ".join(
                f"`{number}`"
                for number in st.session_state.sorted_array
            )

            st.markdown(final_array_text)


            if verify_sorting(st.session_state.sorted_array):

                st.success(
                    "Sorting Correctness: PASSED"
                )

            else:

                st.error(
                    "Sorting Correctness: FAILED"
                )


        # Summary Cards

        st.subheader("Sorting Summary")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Array Size",
                len(st.session_state.array)
            )

        with col2:

            st.metric(
                "Total Operations",
                len(st.session_state.steps)
            )

        with col3:

            st.metric(
                "Status",
                "Completed"
            )


    # 10. Footer

    st.divider()

    st.markdown(
        """
        <div style="
            text-align: center;
            color: #77738A;
            font-size: 10px;
            font-weight: 700;
            letter-spacing: 1.5px;
            padding: 10px;">
            HEAP VISUALIZATION · DATA STRUCTURES 
        </div>
        """,
        unsafe_allow_html=True
    )