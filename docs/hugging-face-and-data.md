[← Back to overview](../README.md)

# Hugging Face and data: what is free, and which data each session uses

**The rule for this course:** use only the **free** parts of Hugging Face, and only **public datasets that match each session's topic**. Anything that costs money is either replaced by a free option or listed in the budget.

*Checked December 2026. Hugging Face changes its free tier often, so re-check the [pricing page](https://huggingface.co/pricing) before the semester.*

---

## 1. Hugging Face: free vs. paid

| Feature | Free account | What it costs otherwise | Used in this course? |
|---|---|---|---|
| Browse the Hub, download models and datasets | ✅ Free | | ✅ Sessions 1 to 6, 9, 11, 12 |
| `transformers` and `datasets` libraries | ✅ Free (open source) | | ✅ Run in free Colab or on a laptop |
| Upload datasets and models | ✅ Free. Public storage is "best effort"; **100 GB private** storage ([storage limits](https://huggingface.co/docs/hub/storage-limits)) | PRO: 1 TB private | ✅ Project milestone M1 (dataset), homework 1B (optional model) |
| HF Learn courses (LLM, Agents, smol...) | ✅ Free | | ✅ Readings |
| **Inference Providers** (call models through HF's API) | ❌ **No monthly credits**: free users must buy credits ([pricing](https://huggingface.co/docs/inference-providers/pricing)) | PRO: $2/month included; Team: $2 per seat | ❌ **Not used.** Replaced by one hosted provider (course budget) and free local models with Ollama |
| Spaces: static pages | ✅ Free | | Optional |
| Spaces: **Gradio on ZeroGPU** | ✅ Up to **2 apps**, only if the account is **verified and older than 30 days**; **5 GPU minutes per day** ([ZeroGPU docs](https://huggingface.co/docs/hub/spaces-zerogpu)) | PRO: 8× quota | ✅ Session 10, for apps that run a Hub model |
| Spaces: Gradio or Docker on **CPU** | ❌ Requires PRO since mid-2026 ([forum report](https://discuss.huggingface.co/t/new-free-accounts-cannot-create-cpu-basic-gradio-spaces-only-zerogpu-available/177629)) | PRO: $9/month | ❌ Apps that only call an API go to free [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud) instead |
| PRO account | | $9/month per person | Not required |
| Team organization | | $20/month per user; gives every member PRO benefits | Only if the school wants to remove all limits |

**Two consequences for the course calendar**

1. Students must **create and verify their Hugging Face account in session 1** (ideally before the course starts), or their account will not be 30 days old by the deployment session.
2. The course needs a small budget for **one hosted LLM provider**. Everything else can run for free.

## 2. Free compute

| Option | Use | Note |
|---|---|---|
| Student laptops | Session 2 and homework 1 (small GPT), local models with [Ollama](https://docs.ollama.com/API/openai-compatibility) | Raschka's code is designed to run on a regular laptop |
| [Google Colab](https://research.google.com/colaboratory/faq.html) (free tier) | Embeddings, small models, fine-tuning in homework 1B | GPU access is not guaranteed on the free tier, so notebooks use very small models |

## 3. Data used in each session

Every dataset below was checked on the Hugging Face Hub (or, for 10-K PDFs, on GitHub) in December 2026.

| Session | Topic | Dataset | Size | What students do with it | License |
|---|---|---|---|---|---|
| 1 | Intro, tokens, embeddings | [PolyAI/banking77](https://huggingface.co/datasets/PolyAI/banking77) | 13,083 customer queries, 77 intents | Count tokens and cost, embed queries, find similar ones, zero-shot labels | CC BY 4.0 |
| 2 | How LLMs are built | Sample text from the [Raschka repository](https://github.com/rasbt/LLMs-from-scratch); [PolyAI/banking77](https://huggingface.co/datasets/PolyAI/banking77) | One short story; 13,083 queries | Look at attention weights and train a tiny GPT (homework 1A); prompting vs. fine-tuning on intent classification (homework 1B) | Public domain text; CC BY 4.0 |
| 3 | Structured outputs | [bitext customer support](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset) | 26,872 messages | Extract category and intent with a schema; first look at accuracy against the true labels | CDLA-Sharing-1.0 |
| 4 | Evaluation foundations | [bitext customer support](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset) (same task as session 3) | 297 messages, split into dev and test | Compare two models on accuracy, confusion matrix, cost and latency, with bootstrap confidence intervals | CDLA-Sharing-1.0 |
| 5 | Prompt and context engineering | [zeroshot/twitter-financial-news-sentiment](https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment) | 10K to 100K headlines | Zero-shot vs. few-shot prompts on a dev set, compared on accuracy and cost; the winner runs once on a test set | MIT |
| 6 | RAG | [PatronusAI/financebench](https://huggingface.co/datasets/PatronusAI/financebench) + 10-K PDFs on [GitHub](https://github.com/patronus-ai/financebench) | 150 questions with answers and evidence | Build RAG over annual reports; measure whether retrieval finds the evidence | CC BY-NC 4.0 |
| 7 | Tools and MCP | *Acme Outdoor* (synthetic, in the [lab](../labs/session-07-agent-from-scratch/README.md)); optional [gretelai/synthetic_text_to_sql](https://huggingface.co/datasets/gretelai/synthetic_text_to_sql) | 288 rows; text-to-SQL pairs | Agent with sales tools; text-to-SQL discussion | MIT (course); Apache 2.0 |
| 8 | Harness | *Acme Outdoor* | 288 rows | Same agent, now with state, permissions and tracing | MIT (course) |
| 9 | Workflows and loops | [bitext customer support](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset) | as above | Workflow vs. agent vs. loop on 50 messages (100 if time allows) | CDLA-Sharing-1.0 |
| 10 | Build and deploy | The team's own project data | | Publish the app | Team's |
| 11 | Evaluating apps and agents | [PatronusAI/financebench](https://huggingface.co/datasets/PatronusAI/financebench), *Acme Outdoor* and the team's test set | 150 questions; 288 rows | LLM-as-judge vs. human labels; agent trajectories; a regression test after a prompt change | CC BY-NC 4.0; MIT (course) |
| 12 | Security | [deepset/prompt-injections](https://huggingface.co/datasets/deepset/prompt-injections) | Under 1,000 labeled prompts | Measure how many injections get through, before and after a defense | Apache 2.0 |

**Why these datasets:** each one is public, small enough for free Colab or a laptop, from a **business setting** (banking, customer support, finance, retail) and **labeled**, so students can measure results instead of judging them by eye.

**Licenses:** all allow classroom use. FinanceBench is non-commercial (CC BY-NC 4.0), which is fine for teaching but not for a startup product. bitext uses CDLA-Sharing-1.0, which asks that changes to the data be shared under the same terms.

## 4. Rules for the teams' own project data

- **Public or synthetic only.** Never confidential employer data or personal data: it will be uploaded to the Hub and sent to external APIs.
- Every project needs **documents** (for RAG) and **tabular data** (for tools), checked at milestone M1.
- Record the source and license of every dataset in the project README.
- Synthetic data is welcome: the *Acme Outdoor* generator in the lab shows how to build a realistic dataset with a planted pattern to discover.
