# GPT-6.3 Astra prompt decisions

Use only the relevant section. These are drafting rules. Do not call a paid API to produce a prompt. For live parameters, rates or quotas verify the linked official pages at use time. If unavailable, label assumptions and avoid exact unverified claims.

## Improve a working prompt

Start with the existing wording, preserve schemas, permissions and domain terms. Remove one redundant instruction at a time. Compare the baseline and candidate on identical representative inputs with the same model, tools and reasoning settings. When changing models, first hold the prompt constant. Check contract validity, task success and unnecessary constraints before comparing latency or token usage. Report observations separately from predictions.

Source · [Model guide and prompting practices](https://developers.openai.com/api/docs/guides/latest-model)

## Responses API

Keep reusable policy and output contracts in the initial developer message. Put request-specific material in user input. Use clearly delimited data fields and never splice untrusted text into privileged instructions. Place stable examples before changing inputs. Include contrasting examples only when they resolve ambiguity.

For chains using `previous_response_id`, the initial developer message remains in context. Top-level `instructions` apply to one request. Supply them again only if still needed. Preserve strict JSON keys, types and allowed values. If asked about enforcement, distinguish a schema configured through Structured Outputs from a textual request for JSON.

Source · [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering)

## Persistent reasoning

Use the case for persistence only when the executor can check progress across attempts. A prompt cannot switch it on. For an API audit or integration request, verify the current beta contract. At review, Responses required `reasoning.experimental.persistent.deadline` set to `"24h"`, the hosted `clock` tool and no fixed `reasoning.effort`. A user limit such as 45 minutes belongs in the task and should be enforced by the client for a hard cutoff. Do not turn it into an unsupported deadline value.

On continuation retain the original reasoning settings, tools and history. Track the actual cutoff. Queue and tool waits count. Compaction and mid-turn instructions do not buy extra time. Treat deadline exhaustion as incomplete and check external effects before replay. Compare quality and usage with fixed effort before recommending a default.

Source · [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning)

## Capability and cost

Check the actual endpoint, tools available to the client and required modalities. Direct audio input and tool-assisted video inspection have different requirements. Never infer file access or quota from the model name.

For a cost prompt, ask the executor to cite dated rates, identify the processing tier, check the input threshold per request and apply the applicable context rate to the whole request. Separate uncached input, cache reads, cache writes by retention, billed output and extra tool charges. Avoid double counting. Multiply each token category by its per-million rate divided by one million, then sum across requests. For unknown output sizes or call counts give conditional scenarios. Keep API estimates separate from subscription allowances.

Source · [Model capabilities and pricing](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
