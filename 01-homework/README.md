cat << 'EOF' > 01-homework/README.md
# Homework 1: GPU Media Worker

- **Creative Idea:** 10 visual study flashcards illustrating core IT and cloud certification concepts.
- **Model & Modality:** Sana (`Sana 1.6B`) — Image
- **Execution & GPU:** Nebius Serverless AI Endpoint on Preemptible `NVIDIA L40S Intel` (`$0.81/hr`)

## Timing & Cost Summary (Lesson 05 Method)
- **Container Startup Time ($T_{\text{startup}}$):** `180.00 s`
- **Model Load Overhead ($T_{\text{load}}$):** `3.58 s`
- **Individual Generation Times (10 assets):** `[7.98, 3.68, 4.50, 3.87, 4.32, 4.50, 4.50, 4.09, 4.91, 4.40]` s
- **Median Generation Time:** `4.45 s`
- **Fixed Cost per Run:** `$0.0413`
- **Variable Cost per Asset:** `$0.001001`
- **Cost per Asset at N = 10:** `$0.00513`
- **Projected Cost per Asset at N = 1000:** `$0.00104`
EOF

