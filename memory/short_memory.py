from config import MAX_MEMORY


def add_memory(state, text):

    memory = state.get("memory", [])

    memory.append(text)

    state["memory"] = memory[-MAX_MEMORY:]

    return state