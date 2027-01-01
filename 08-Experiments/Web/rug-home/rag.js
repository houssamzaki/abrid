async function requestRug(path, contentType, body) {
  const response = await fetch(path, {
    method: "POST",
    headers: {"Content-Type": contentType},
    body,
  });
  const result = await response.json();
  if (!response.ok) {
    throw new Error(typeof result.detail === "string" ? result.detail : "Check your input and try again.");
  }
  return result;
}

function onRugSubmit(formId, statusId, pending, submit) {
  const form = document.getElementById(formId);
  const status = document.getElementById(statusId);
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (location.protocol === "file:") {
      status.textContent = "Open Rug through the local server to use your sources.";
      return;
    }
    const button = form.querySelector("button");
    button.disabled = true;
    status.textContent = pending;
    try {
      status.textContent = await submit();
    } catch (error) {
      status.textContent = error.message;
    } finally {
      button.disabled = false;
    }
  });
}

onRugSubmit("rag-upload", "rag-upload-status", "Indexing document…", async () => {
  const file = document.getElementById("rag-file").files[0];
  const query = new URLSearchParams({filename: file.name});
  const result = await requestRug("/api/sources?" + query, "application/octet-stream", file);
  return `Indexed ${result.source} (${result.passages} passages).`;
});

onRugSubmit("rag-ask", "rag-answer", "Looking through your sources…", async () => {
  const citations = document.getElementById("rag-citations");
  citations.replaceChildren();
  const question = document.getElementById("rag-question").value;
  const result = await requestRug("/api/ask", "application/json", JSON.stringify({question}));
  for (const {id, source, page, text} of result.citations) {
    const item = document.createElement("li");
    const excerpt = document.createElement("details");
    const label = document.createElement("summary");
    label.textContent = `[${id}] ${source}${page ? `, page ${page}` : ""}`;
    const passage = document.createElement("p");
    passage.textContent = text;
    excerpt.append(label, passage);
    item.append(excerpt);
    citations.append(item);
  }
  return result.answer;
});
