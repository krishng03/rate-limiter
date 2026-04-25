const pingBtn = document.getElementById("ping-btn");
const resultEl = document.getElementById("result");

const setResult = (message, type) => {
  resultEl.textContent = message;
  resultEl.classList.remove("success", "error");
  if (type) {
    resultEl.classList.add(type);
  }
};

const pingLimitedEndpoint = async () => {
  pingBtn.disabled = true;
  setResult("Calling /limited...", null);

  try {
    const response = await fetch("/limited");
    const data = await response.json();

    if (response.ok) {
      setResult(data.message || "Request successful.", "success");
      return;
    }

    setResult(data.detail || "Request failed.", "error");
  } catch (error) {
    setResult("Network error. Please try again.", "error");
  } finally {
    pingBtn.disabled = false;
  }
};

pingBtn.addEventListener("click", pingLimitedEndpoint);
