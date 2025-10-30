# Instructor Materials

This directory contains materials for instructors only. Students don't need to access these files.

## Contents

### WORKSHOP_PLAN.md
**Detailed implementation plan and teaching guide**
- Complete TODO list for workshop preparation
- Detailed module breakdown with timing
- Teaching tips and common questions
- Extension ideas for advanced students
- Success criteria and evaluation
- Resource links

**Use this for:**
- Planning workshop delivery
- Understanding module dependencies
- Preparing lecture notes
- Identifying key teaching moments

---

### SETUP_COMPLETE.md
**Setup completion summary and verification guide**
- What was built (complete file structure)
- ChatAnywhere integration details
- Student setup instructions
- Workshop timeline and API usage estimates
- Teaching tips and common student questions
- Customization ideas

**Use this for:**
- Verifying workshop setup
- Sharing setup instructions with TAs
- Understanding API usage patterns
- Planning backup strategies

---

### readme.json
**Internal project metadata (empty placeholder)**

---

## Quick Instructor Checklist

### Before Workshop (1 week before)
- [ ] Test all notebooks with ChatAnywhere API
- [ ] Send setup instructions to students
- [ ] Verify all students have GitHub accounts (for API key)
- [ ] Prepare backup screenshots/demos
- [ ] Consider purchasing 1-2 paid API keys ($1 each) as backup
- [ ] Test UI on different browsers

### Day Before Workshop
- [ ] Remind students to get ChatAnywhere API key
- [ ] Have students run `python test_setup.py`
- [ ] Prepare any custom examples
- [ ] Download offline copies of docs (just in case)

### During Workshop
- [ ] Start with 15-min API setup session
- [ ] Demo function calling live (it's magical!)
- [ ] Remind students to test tools directly first (no API calls)
- [ ] Show UI for Module 3 visualization
- [ ] Monitor rate limits

### After Workshop
- [ ] Collect student feedback
- [ ] Note any common issues
- [ ] Update materials based on feedback
- [ ] Share extension project ideas

---

## API Budget Planning

For ChatAnywhere free tier (200 requests/day per key):

| Scenario | Students | Strategy |
|----------|----------|----------|
| **Demo Only** | N/A | 1 instructor key sufficient |
| **Small Class** | 5-10 | Each student gets own key |
| **Medium Class** | 10-25 | Pair programming recommended |
| **Large Class** | 25+ | Consider paid keys or rotate days |

**Paid Option**: $1 = 50,000 requests (very affordable for workshops)

---

## Common Modifications

### Extend Module 1
Add more examples:
- Weather tool (fake API)
- Calculator with history
- Simple database queries

### Extend Module 2
Add more tools:
- File compression
- Text statistics
- Code syntax checking

### Extend Module 3
Add 4th agent:
- Content Summarizer
- File Organizer
- Report Generator
- Code Reviewer

---

## Troubleshooting Student Issues

### "Rate limit exceeded"
- Check if multiple students on same IP
- Suggest waiting till next day
- Consider paid backup keys
- Show how to test tools directly (no API)

### "API connection timeout"
- Try alternate endpoint: `https://api.chatanywhere.tech/v1`
- Check school firewall settings
- Use mobile hotspot as backup

### "Agent not delegating properly"
- Show console output with delegation logs
- Explain orchestrator needs clear instructions
- Demo with simpler tasks first

### "Notebooks not working"
- Verify `sys.path.append('.')` in first cell
- Restart Jupyter kernel
- Re-run setup cells

---

## Additional Resources

### For Deeper Understanding
- [OpenAI Cookbook](https://cookbook.openai.com/)
- [LangChain Docs](https://python.langchain.com/)
- [AutoGen Paper](https://arxiv.org/abs/2308.08155)
- [Anthropic Prompt Engineering](https://docs.anthropic.com/claude/docs/prompt-engineering)

### For Production Use
- Add proper error handling
- Implement retry logic
- Add logging and monitoring
- Use async for parallel agents
- Add vector database for memory
- Implement cost tracking

---

## Contact

**Instructor**: Luke Guo
**Course**: CS124H
**Repo**: [Your GitHub URL]

For updates to workshop materials, check the main README.md in the project root.
