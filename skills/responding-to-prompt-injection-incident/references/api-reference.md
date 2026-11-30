# API Reference - Responding To Prompt Injection Incident

## Detect

```bash
# garak: scan an LLM endpoint for prompt injection
python -m garak --model_type rest --model_name $ENDPOINT --probes promptinject

# PyRIT: run an attack
python -c "
from pyrit.orchestrator import PromptSendingOrchestrator
from pyrit.prompt_target import OpenAIChatTarget
"
```

## Contain

```text
1. Disable the affected tool/function calling.
2. Rotate any credentials the model had access to.
3. Review the tool invocation logs for unauthorized actions.
4. Add input validation and output filtering.
```
