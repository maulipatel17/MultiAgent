
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from getpass import getpass


api_key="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"
llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0,
    api_key=api_key
)


class State(TypedDict):
    topic: str
    outline: str
    blog: str
    evaluation: str


def llm_call(role, prompt):

    response = llm.invoke([
        {
            "role": "system",
            "content": role
        },
        {
            "role": "user",
            "content": prompt
        }
    ])

    return response.content



def blog_creator(s):

    print("\n========== AGENT 1: BLOG CREATOR ==========")

    outline = llm_call(
        "You are a professional blog planner. Create an attractive title and detailed outline.",

        f"Create a blog outline on this topic: {s['topic']}"
    )

    print("\nBLOG OUTLINE:")
    print(outline)

    return {
        "outline": outline
    }



def blog_writer(s):

    print("\n========== AGENT 2: BLOG WRITER ==========")

    blog = llm_call(
        "You are a professional blog writer. Write an informative and engaging blog using simple English.",

        f"""
        Topic: {s['topic']}

        Blog Outline:
        {s['outline']}

        Write a complete blog with:
        1. Attractive title
        2. Introduction
        3. Main headings
        4. Detailed explanation
        5. Examples
        6. Conclusion
        """
    )

    print("\nGENERATED BLOG:")
    print(blog)

    return {
        "blog": blog
    }


def blog_evaluator(s):

    print("\n========== AGENT 3: BLOG EVALUATOR ==========")

    evaluation = llm_call(
        "You are a professional blog evaluator and editor. Analyze the blog carefully.",

        f"""
        Evaluate the following blog:

        {s['blog']}

        Check:
        1. Grammar and spelling
        2. Content quality
        3. Readability
        4. Blog structure
        5. Relevance to topic

        Give:
        1. Score out of 10
        2. Strengths
        3. Weaknesses
        4. Suggestions for improvement
        5. Final conclusion
        """
    )

    print("\nBLOG EVALUATION:")
    print(evaluation)

    return {
        "evaluation": evaluation
    }


graph_blog = StateGraph(State)

graph_blog.add_node("blog_creator", blog_creator)
graph_blog.add_node("blog_writer", blog_writer)
graph_blog.add_node("blog_evaluator", blog_evaluator)


graph_blog.add_edge(START, "blog_creator")
graph_blog.add_edge("blog_creator", "blog_writer")
graph_blog.add_edge("blog_writer", "blog_evaluator")
graph_blog.add_edge("blog_evaluator", END)

app = graph_blog.compile()

topic = input("\nEnter your blog topic: ")



result = app.invoke({

    "topic": topic,
    "outline": "",
    "blog": "",
    "evaluation": ""

})

print("\n\n========== FINAL RESULT ==========")

print("\nFINAL BLOG:")
print(result["blog"])

print("\nFINAL EVALUATION:")
print(result["evaluation"])

print("\n========== WORKFLOW COMPLETED ==========")