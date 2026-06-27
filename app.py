import streamlit as st

from quiz_generator import generate_quiz


st.title("AI Powered Quiz Builder")



topic = st.text_input(
"Enter Topic"
)



if st.button("Generate Quiz"):



    quiz = generate_quiz(topic)



    st.session_state.quiz = quiz




if "quiz" in st.session_state:



    answers=[]



    for i,q in enumerate(st.session_state.quiz):



        st.subheader(


        f"Question {i+1}"

        )


        choice=st.radio(


        q["question"],


        q["options"],


        key=i


        )


        answers.append(choice)





    if st.button("Submit"):



        score=0




        st.write("Results")




        for i,q in enumerate(st.session_state.quiz):



            correct=q["correct_answer"]



            user=answers[i]




            if user==correct:


                score+=1




            st.write(


            "Question",i+1

            )


            st.write(


            "Your Answer:",user

            )


            st.write(


            "Correct Answer:",correct

            )




        st.success(


        f"Score : {score}/5"

        )
