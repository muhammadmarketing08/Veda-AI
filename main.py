from app.core.brain import VedaBrain
from app.ui.main_window import MainWindow
from app.utils.threading_helper import run_in_background

from app.memory.knowledge_memory import KnowledgeMemory


brain = VedaBrain()
knowledge = KnowledgeMemory()

window = None


def send_message(event=None):

    message = window.input.get_message().strip()

    if not message:
        return "break"

    window.chat.add_user_message(message)
    window.chat.show_thinking()

    window.input.clear()
    window.status.set_status("🧠 Thinking...")

    run_in_background(
        lambda: process_message(message)
    )

    return "break"


def process_message(message):

    try:

        reply = brain.process(message)

        window.after(
            0,
            lambda: update_ui(reply)
        )

    except Exception as e:

        window.after(
            0,
            lambda: update_ui(f"❌ Error:\n{e}")
        )


def update_ui(reply):

    window.chat.replace_thinking(reply)

    if brain.pending_request:

        window.memory.show_request(
            brain.pending_request.question
        )

    else:

        window.memory.hide()

    window.status.set_status("🟢 Ready")


# ==========================
# Memory Buttons
# ==========================

def memory_yes():

    if brain.pending_request is None:
        return

    request = brain.pending_request

    if request.memory_type == "memory":

        brain.memory.remember(
            request.key,
            request.value
        )

    elif request.memory_type == "knowledge":

        knowledge.add(
            "أنا",
            request.relation,
            request.value
        )

    brain.pending_request = None

    window.memory.hide()

    window.chat.add_veda_message(
        "🧠 تم حفظ هذه المعلومة في ذاكرتي."
    )


def memory_no():

    brain.pending_request = None

    window.memory.hide()

    window.chat.add_veda_message(
        "حسنًا، لن أحفظ هذه المعلومة."
    )


window = MainWindow(send_message)

window.memory.set_callbacks(
    memory_yes,
    memory_no
)

window.mainloop()