from graph.workflow import build_graph

app = build_graph()

def run(image_url, text):
    return app.invoke({
        "image_url": image_url,   # already data URL now
        "text": text
    })