import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Job Recommendation System", page_icon="💼")

st.title("💼 AI Job Recommendation System")
st.write("Tell me what skills you've got and I'll try to find jobs that fit. (still a work in progress, bear with me 🙂)")

# TODO: eventually move this to a proper database instead of a csv
try:
    jobs_df = pd.read_csv("jobs.csv")
except FileNotFoundError:
    st.error("Couldn't find jobs.csv — make sure it's in the same folder as this script.")
    st.stop()

skills_input = st.text_input("Your skills (comma separated, e.g. python, sql, excel)")


def clean_skills(raw_text):
    # basic cleanup - lowercase + strip whitespace so "Python " and "python" count as the same thing
    return [s.strip().lower() for s in raw_text.split(",") if s.strip()]


if st.button("Recommend Jobs"):

    if not skills_input.strip():
        st.warning("You forgot to enter any skills 👀")
    else:
        my_skills = clean_skills(skills_input)
        matches = []

        for _, row in jobs_df.iterrows():
            job_skills = clean_skills(row["Skills"])
            overlap = set(my_skills) & set(job_skills)

            if len(overlap) > 0:
                match_pct = int((len(overlap) / len(job_skills)) * 100)
                matches.append((row["Job Role"], match_pct))

        if matches:
            st.success("Found a few things that might work for you:")
            matches.sort(key=lambda x: x[1], reverse=True)

            for job_title, pct in matches:
                st.success(job_title)
                st.progress(pct)
                st.caption(f"Match score: {pct}%")
        else:
            st.error("Hmm, nothing matched. Maybe try listing a couple more skills?")


st.divider()
st.subheader("🤖 Career Advisor (beta)")

if st.button("Get Career Advice"):

    if not skills_input.strip():
        st.warning("Add your skills up top first, then hit this button again.")
    else:
        my_skills = clean_skills(skills_input)
        st.success("Okay, here's what I'd suggest:")

        # honestly this part is just a bunch of if-statements for now,
        # want to swap it for something smarter later (maybe an actual model?)
        if "python" in my_skills:
            st.write("✅ Python's a great fit for Developer or AI/ML Intern roles.")

        if "sql" in my_skills:
            st.write("✅ SQL comes up a lot for Data Analyst and Backend roles.")

        if "excel" in my_skills:
            st.write("✅ Excel is still surprisingly in-demand for Data Analyst jobs.")

        if "java" in my_skills:
            st.write("✅ Java's solid if you're eyeing Software Developer roles.")

        st.subheader("📚 Might be worth learning next")
        good_to_know = ["Git", "GitHub", "Pandas", "NumPy", "Streamlit", "Machine Learning"]

        skills_to_add = [s for s in good_to_know if s.lower() not in my_skills]

        if skills_to_add:
            for skill in skills_to_add:
                st.write(f"🔹 {skill}")
        else:
            st.write("Honestly? You've got most of the basics covered already 🎉")

        st.subheader("🛣️ Rough roadmap (nothing set in stone)")
        st.markdown("""
1. Get comfortable with Python basics  
2. Pick up SQL  
3. Learn Pandas & NumPy for data work  
4. Get used to Git & GitHub  
5. Try building something small with Streamlit  
6. Put together a couple of real projects (not just tutorials)  
7. Practice common interview questions  
8. Start applying — don't wait until you feel "ready"
""")

        st.subheader("🎯 Interview tips that actually helped me")
        st.markdown("""
- Code a little every day, even 20-30 mins adds up over time  
- Know your SQL basics cold, it comes up more than you'd think  
- Push your projects to GitHub so people can actually see your work  
- Practice *explaining* your code out loud, not just writing it  
- Update your resume after every project, don't let it go stale
""")
    
