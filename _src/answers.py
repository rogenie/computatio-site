# Computatio Answers: buyer-question articles on computatio.io/answers/.
# Written and published by the "Computatio Answers publisher" scheduled task, following _src/ANSWERS_PUBLISHING.md.
# Each answer is a dict; the build shows it from its "published" date (Pacific time).
#
# {
#   "slug": "how-much-does-a-bookkeeper-cost",          # must match its calendar item
#   "published": "YYYY-MM-DD", "updated": "YYYY-MM-DD",  # updated = last fact check
#   "question": "How much does a bookkeeper cost for a small business?",   # H1, the exact question
#   "title": "...| Computatio",                          # optional search title, under 65 characters
#   "desc": "...",                                       # meta description, 140-160 characters
#   "answer": "Two-sentence direct answer with the key number and its condition.",
#   "sections": [("Question-style heading", "<p>HTML</p>"), ...],
#   "help": "<p>2-3 sentences: signs you've outgrown doing it yourself.</p>",
#   "service": "monthly" | "cleanup" | "tax",            # which service the help box links to
#   "faq": [("Question?", "Answer."), ...],               # 3-5 pairs
#   "sources": [("Title", "https://..."), ...],          # pages opened during the run
# }

ANSWERS = [
{
 "slug": "how-to-catch-up-on-bookkeeping",
 "published": "2026-11-19", "updated": "2026-11-21",
 "question": "How do I catch up on months of bookkeeping before taxes?",
 "title": "How to Catch Up on Months of Bookkeeping | Computatio",
 "desc": "Gather every bank and card statement, then reconcile each account one month at a time, oldest first, until the difference is $0.00. Then categorize and review.",
 "answer": "To catch up on months of bookkeeping, gather every bank and credit card statement for the gap, then reconcile each account one month at a time, oldest month first, until the difference in QuickBooks Online or Xero is $0.00. Once every month is reconciled and every transaction is categorized and split between business and personal, you can run a profit and loss report your tax preparer can actually use.",
 "sections": [
  ("What do I need to gather before I start?",
   "<p>Start with the documents, not the software. For most small businesses, the IRS says the business checking account is the main source for entries in the books, so your bank statements come first. Then collect the supporting documents the IRS lists: sales slips, paid bills, invoices, receipts, deposit slips and canceled checks.</p>"
   "<ul><li>Every monthly statement for each business bank account and credit card, for every month you're behind.</li>"
   "<li>Your sales records: invoices you sent, payment processor reports and any Forms 1099 you received.</li>"
   "<li>Bills and receipts for expenses, especially anything over a few hundred dollars and anything for equipment.</li>"
   "<li>Payroll reports, if you have employees, and a list of contractors you paid.</li>"
   "<li>Loan statements, so you can split principal from interest.</li></ul>"
   "<p>Download statements as PDFs from each bank's website. Bank feeds in your software can skip or duplicate transactions, so the statement is the record you check against.</p>"),
  ("What order should I do the work in?",
   "<p>Work one account at a time and go in date order. Each month's ending balance becomes the next month's beginning balance, so a mistake in an early month carries into every month after it. Finishing the oldest month first means you only fix each problem once.</p>"
   "<table><thead><tr><th>Step</th><th>What you do</th><th>You're done when</th></tr></thead><tbody>"
   "<tr><td>1. Gather</td><td>Collect statements and documents for every account and month.</td><td>You have a statement for every month, no gaps.</td></tr>"
   "<tr><td>2. Import</td><td>Get every transaction into the software from the bank feed or a statement upload.</td><td>Each month's transactions are in the books.</td></tr>"
   "<tr><td>3. Categorize</td><td>Give every transaction an income or expense category.</td><td>Nothing is left in uncategorized or &ldquo;Ask my accountant.&rdquo;</td></tr>"
   "<tr><td>4. Separate personal</td><td>Move personal spending to owner draws or owner contributions.</td><td>No personal purchases sit in business expenses.</td></tr>"
   "<tr><td>5. Reconcile</td><td>Match the books to each statement, oldest month first.</td><td>The difference is $0.00 for every month.</td></tr>"
   "<tr><td>6. Review</td><td>Read the profit and loss and balance sheet for each month.</td><td>Nothing looks out of place compared with what you know happened.</td></tr>"
   "</tbody></table>"),
  ("How does reconciling actually work?",
   "<p>Reconciling means checking that the transactions in your books match your bank or card statement for the same period. In QuickBooks Online, you enter the statement's ending balance and date, then check off matching transactions until the difference is $0.00, which Intuit says means the account is balanced. Intuit's help page also says to make sure all transactions for the statement period are added and categorized first.</p>"
   "<p>If the difference won't reach $0.00, look for duplicates from the bank feed, a missing transaction, or an amount typed wrong. Avoid forcing it with an adjustment: in its reconcile video, Intuit says to talk to your accountant before letting QuickBooks create an adjusting entry. If you want to learn the do-it-yourself method step by step, BookByte's guide on <a href=\"https://bookbytellc.com/bookkeeping/do-your-own-bookkeeping/\">how to do your own bookkeeping when you're self-employed</a> walks through it.</p>"),
  ("What do I do about personal spending in business accounts?",
   "<p>Pull it out of your business expenses instead of guessing at a deduction. If you're a sole owner, record personal purchases paid from the business account as owner draws, and business costs you paid personally as owner contributions. The IRS says you must be able to prove certain elements of an expense to deduct it, so anything you can't explain with a receipt or statement should not stay in an expense category.</p>"
   "<p>Going forward, keep one business checking account and one business card, and use them only for the business. That one habit makes next year's catch-up much smaller.</p>"),
  ("Example: a 6-person design studio six months behind",
   "<p>These are made-up numbers to show the shape of the work, not a real client.</p>"
   "<ul><li>The studio has 1 checking account and 2 credit cards, behind from May to October: 3 accounts &times; 6 months = 18 statements to reconcile (made-up numbers).</li>"
   "<li>It averages about 120 transactions a month across the 3 accounts, so about 720 transactions need a category (made-up numbers).</li>"
   "<li>In the June checking reconciliation, the difference is $1,240. The cause is a client payment that came in through the bank feed twice. Deleting the duplicate brings June to $0.00, and July then starts from the correct balance (made-up numbers).</li>"
   "<li>Owner lunches and a family streaming service on one card, about $85 a month, get moved to owner draws (made-up numbers).</li></ul>"
   "<p>If the studio had started with October instead, the duplicate in June would have made every later month look wrong, and the owner would have chased the same $1,240 five times.</p>"),
  ("What if I run out of time before the tax deadline?",
   "<p>Individuals can request up to 6 more months to file their federal return, according to the IRS, and the request has to be made by the return's original due date to avoid the late-filing penalty. But the IRS is clear that an extension of time to file is not an extension of time to pay. If you expect to owe, estimate the amount from the months you've finished and pay it by the original due date.</p>"
   "<p>Deadlines and extension forms differ for partnerships, S-corps and corporations, so ask your tax preparer which dates apply to your business. Keep your records afterward too: the IRS says to keep them as long as needed to prove the income or deductions on a return, and employment tax records for at least 4 years.</p>"),
 ],
 "help": "<p>It's time to get help when you're more than two or three months behind, when a reconciliation won't reach $0.00 after an hour of searching, or when business and personal spending are mixed across several accounts. At that point the hours you spend catching up usually cost more than the work they replace. A <a href=\"/books-cleanup/\">fixed-price books cleanup</a> gets you current, and <a href=\"/monthly-bookkeeping/\">Monthly Books</a> keeps you there; with either, a person reviews and signs off on every account.</p>",
 "service": "cleanup",
 "faq": [
  ("How long does it take to catch up on bookkeeping?", "It depends on how many accounts and months you're behind and how many transactions each month has. Count your statements and transactions first; that number tells you more than any general estimate."),
  ("Should I start with the most recent month or the oldest?", "Start with the oldest month. Each month's ending balance is the next month's beginning balance, so fixing early months first stops errors from carrying forward."),
  ("Can I just use the bank feed instead of statements?", "Use the bank feed to bring transactions in, but reconcile against the actual statement. Feeds can duplicate or miss transactions, and the statement is what proves the balance."),
  ("Does filing an extension give me more time to pay taxes?", "No. The IRS says an extension of time to file is not an extension of time to pay, so estimate and pay what you owe by the original due date."),
  ("What does a books cleanup cost?", "Pricing usually depends on the number of accounts, months behind and transaction volume. Computatio's Books Cleanup is a fixed price between $500 and $1,500, agreed before work starts."),
 ],
 "sources": [
  ("IRS: What kind of records should I keep", "https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"),
  ("IRS: Recordkeeping", "https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping"),
  ("IRS Topic no. 304, Extensions of time to file your tax return", "https://www.irs.gov/taxtopics/tc304"),
  ("Intuit: Reconcile an account in QuickBooks Online", "https://quickbooks.intuit.com/learn-support/en-us/help-article/statement-reconciliation/reconcile-account-quickbooks-online/L3XzsllsK_US_en_US"),
 ],
},
{
 "slug": "is-my-agency-profitable",
 "published": "2026-11-24", "updated": "2026-11-24",
 "question": "How do I know if my agency is actually profitable?",
 "title": "How to Know if Your Agency Is Actually Profitable | Computatio",
 "desc": "Read a reconciled profit and loss report: subtract direct delivery costs for gross profit, then all other expenses and a fair owner pay for true net profit.",
 "answer": "Your agency is actually profitable when a reconciled profit and loss report shows money left over after you subtract the direct cost of delivering client work, every overhead expense and a fair wage for the time you put in. If profit only appears because you paid yourself nothing, or because the books are missing transactions, the agency is not yet profitable in a way you can rely on.",
 "sections": [
  ("Why can revenue look fine while cash is tight?",
   "<p>Revenue, profit and cash measure different things. The U.S. Small Business Administration (SBA) describes a profit and loss statement as a report that measures net income or loss over a defined period of time. Cash is simply what is in the bank today.</p>"
   "<p>The gap usually comes from timing. The IRS explains that under the accrual method you generally report income in the tax year you earn it, regardless of when payment is received. So an agency that invoiced $40,000 in October can show a strong October profit while the money arrives in December. Contractors, payroll and software subscriptions still leave the bank on schedule.</p>"
   "<p>QuickBooks Online lets you see both views. Intuit says a cash-basis report counts income or expenses only once you get a payment or pay a bill, while an accrual-basis report counts them whether or not the invoice or bill was paid. Run the same month both ways and compare.</p>"),
  ("What's the difference between gross profit and net profit?",
   "<p>Gross profit tells you whether client work pays for itself. Net profit tells you whether the whole business does. The SBA defines gross profit as income less cost of goods sold, and cost of goods sold as the direct cost of producing your product or service. For an agency, that usually means contractor and freelancer costs, wages for the people doing billable work, and any costs you pass through on a client's behalf.</p>"
   "<p>Net income is what is left after all expenses: rent, software, insurance, sales and admin time, and taxes. Use the SBA's two ratios to compare months of different sizes:</p>"
   "<table><thead><tr><th>Measure</th><th>Formula</th><th>What it answers</th></tr></thead><tbody>"
   "<tr><td>Gross profit</td><td>Revenue &minus; direct delivery costs</td><td>Does client work cover the people and tools that deliver it?</td></tr>"
   "<tr><td>Gross profit margin</td><td>(Revenue &minus; direct costs) &divide; revenue</td><td>How much of each dollar of fees is left after delivery?</td></tr>"
   "<tr><td>Net profit</td><td>Revenue &minus; all expenses</td><td>Does the business make money after overhead?</td></tr>"
   "<tr><td>Profit margin</td><td>(Revenue &minus; all expenses) &divide; revenue</td><td>How much of each dollar of fees the business keeps</td></tr>"
   "<tr><td>Profit after owner pay</td><td>Net profit &minus; a fair wage for your hours</td><td>Would the agency still make money if you hired someone to do your job?</td></tr>"
   "</tbody></table>"
   "<p>These only work if direct costs are in their own section of the chart of accounts. If contractors sit in the same bucket as office supplies, gross profit can't be measured.</p>"),
  ("How should I count my own pay?",
   "<p>Owner pay is where agency profit is most often overstated. If you are a sole proprietor or single-member LLC, the money you take out is usually recorded as an owner draw, which does not appear on the profit and loss report. A report that shows $8,000 of monthly profit may be the only thing paying you.</p>"
   "<p>To test real profitability, subtract what it would cost to pay someone else for the work you do. If that leaves nothing, the agency is a job that pays you, not yet a business that earns a profit on top of your wage.</p>"
   "<p>If your agency is an S corporation, the IRS says it must pay reasonable compensation to a shareholder-employee for services before non-wage distributions may be made. The IRS lists factors such as duties and responsibilities, time and effort devoted to the business, and what comparable businesses pay for similar services. Ask your tax preparer what fits your situation.</p>"),
  ("How do I read my profit and loss report?",
   "<p>Read the report in the same order every month. In QuickBooks Online, go to Reports, then Standard reports, and choose Profit and Loss Comparison. Intuit's help page says you can set the accounting method to Cash or Accrual and compare to the previous period or the previous year, with a dollar or percent change.</p>"
   "<ul><li><b>Revenue:</b> is it from a few large clients or many? Is any of it a pass-through cost you'll pay out again?</li>"
   "<li><b>Direct costs:</b> did they rise faster than revenue?</li>"
   "<li><b>Gross profit margin:</b> is it steady month to month?</li>"
   "<li><b>Overhead:</b> which subscriptions or fees grew without anyone deciding they should?</li>"
   "<li><b>Net profit:</b> does it hold up after a fair owner wage?</li></ul>"
   "<p>None of this is reliable until every account is reconciled. If you're months behind, start with <a href=\"/answers/how-to-catch-up-on-bookkeeping/\">how to catch up on months of bookkeeping</a>.</p>"),
  ("Example: a 6-person design studio",
   "<p>All of these are made-up numbers to show the math, not results from a real client.</p>"
   "<ul><li>October revenue: $60,000 invoiced, of which $5,000 is printing passed through to a client (made-up numbers).</li>"
   "<li>Direct costs: $22,000 for the designers and freelancers on client work, plus the $5,000 printing (made-up numbers). Gross profit: $60,000 &minus; $27,000 = $33,000, a 55% gross margin. Without the pass-through, fee revenue is $55,000 and fee gross margin is $33,000 &divide; $55,000 = 60% (made-up numbers).</li>"
   "<li>Overhead: $21,000 for rent, software, insurance, an office manager and marketing (made-up numbers). Net profit: $33,000 &minus; $21,000 = $12,000 (made-up numbers).</li>"
   "<li>The owner takes no salary and draws $10,000 a month. Paying someone else to run the studio and lead creative would cost about $11,000 a month (made-up numbers). Profit after owner pay: $12,000 &minus; $11,000 = $1,000 (made-up numbers).</li>"
   "<li>Cash: $35,000 of October invoices won't be paid until December, so the bank balance falls even though October was profitable (made-up numbers).</li></ul>"
   "<p>The studio is profitable, but barely, once the owner's work is counted. Its cash problem is collections timing, not a lack of profit.</p>"),
  ("What should I compare my numbers against?",
   "<p>Compare your agency with itself first. The SBA suggests comparing ratios over three years to find trends and says industry standards are a reference, not a recipe, because what's healthy depends on your company and industry. We don't quote agency benchmark ranges here because we haven't found an official source for them.</p>"
   "<p>Track gross margin and profit after owner pay monthly, and by client if you can. A falling gross margin often means scope creep or underpriced retainers. Flat revenue with rising overhead points to costs that grew without a decision.</p>"),
 ],
 "help": "<p>It's time to get help when you can't answer &ldquo;did we make money last month?&rdquo; within a few days of month-end, when contractors and overhead are mixed in the same accounts, or when the books are more than a month behind. At that point the report you're reading may be wrong in ways you can't see. <a href=\"/monthly-bookkeeping/\">Computatio's Monthly Books</a> closes and reconciles your books each month and sets up your accounts so gross profit is visible; a person reviews and signs off on every account.</p>",
 "service": "monthly",
 "faq": [
  ("Is profit the same as cash in the bank?", "No. Profit measures income minus expenses for a period, while cash depends on when clients pay and when you pay bills. Run your profit and loss report on both a cash and an accrual basis to see the gap."),
  ("Do owner draws show up on the profit and loss report?", "Usually not. For sole proprietors and single-member LLCs, draws are typically recorded in equity, so the report can show a profit that is really your pay."),
  ("What counts as a direct cost for an agency?", "The costs of delivering client work: contractors, freelancers, wages for billable staff and anything you buy on a client's behalf. Keep them in their own section of the chart of accounts so gross profit is visible."),
  ("Should I use cash or accrual reports?", "Look at both. Accrual shows what you earned in a month; cash shows what actually came in and went out. The method on your tax return is a separate choice; ask your tax preparer which one your business uses."),
  ("How often should I check profitability?", "Every month, after all accounts are reconciled. Compare each month with the previous month and the same month last year."),
 ],
 "sources": [
  ("SBA: How to Understand a Profit and Loss Statement", "https://ascent.sba.gov/2a/a6/83cfbd2149a882a791f18f5cd2e6/your-business-financial-strategy-2-1-financial-statements-business-growth-decisions-tool.pdf"),
  ("SBA: Calculate & Analyze Your Financial Ratios", "https://ascent.sba.gov/4b/e9/d831e3d546ab9083d79b1f04f816/your-business-financial-strategy-2-4-financial-statements-business-growth-decisions-tool.pdf"),
  ("IRS Publication 538, Accounting Periods and Methods", "https://www.irs.gov/publications/p538"),
  ("IRS: S corporation compensation and medical insurance issues", "https://www.irs.gov/businesses/small-businesses-self-employed/s-corporation-compensation-and-medical-insurance-issues"),
  ("Intuit: Choose between cash and accrual accounting methods in QuickBooks Online", "https://quickbooks.intuit.com/learn-support/en-us/help-article/product-preferences/choose-cash-accrual-accounting-methods-reports/L64yocn6B_US_en_US"),
 ],
},
{
 "slug": "bank-balance-doesnt-match-quickbooks",
 "published": "2026-11-26", "updated": "2026-11-26",
 "question": "Why doesn't my bank balance match QuickBooks?",
 "title": "Why Your Bank Balance Doesn't Match QuickBooks | Computatio",
 "desc": "Usually timing, duplicates from the bank feed, missing transactions or a wrong opening balance. A monthly reconciliation to $0.00 finds which one it is.",
 "answer": "Your bank balance usually doesn't match QuickBooks Online because of timing (checks and deposits that haven't cleared), duplicate transactions from the bank feed, transactions that never made it into the books, or a wrong opening or beginning balance. Reconciling each account to its bank statement every month, until the difference in QuickBooks Online is $0.00, shows you which of these is causing the gap.",
 "sections": [
  ("Is a mismatch always a mistake?",
   "<p>No. Your bank shows what has cleared the bank today. QuickBooks Online shows everything you've recorded, including checks you wrote that haven't been cashed and deposits that haven't posted yet. Those timing gaps are normal and go away once the items clear.</p>"
   "<p>A mismatch is a problem when it doesn't go away: the same gap month after month, or a gap that grows. That points to something wrong in the books, and the next sections cover the usual causes.</p>"),
  ("What are the common causes, and how do I spot each one?",
   "<p>Most gaps come from one of five causes. Each one leaves a different trail, so check them in this order.</p>"
   "<table><thead><tr><th>Cause</th><th>What it looks like</th><th>How to find it</th></tr></thead><tbody>"
   "<tr><td>Timing</td><td>Books show checks or deposits the bank doesn't yet.</td><td>Compare uncleared items in the register with the bank's activity after the statement date.</td></tr>"
   "<tr><td>Duplicate transactions</td><td>QuickBooks Online balance is off by the exact amount of one transaction.</td><td>Search the register for the same amount on nearby dates; check whether it's on the bank statement once or twice.</td></tr>"
   "<tr><td>Missing transactions</td><td>The bank has a fee, transfer or payment the books don't.</td><td>Tick through the statement line by line during reconciliation.</td></tr>"
   "<tr><td>Wrong opening balance</td><td>The very first reconciliation never balances.</td><td>Compare the opening balance entry with your bank balance for that same day.</td></tr>"
   "<tr><td>Changed past reconciliations</td><td>The beginning balance doesn't match last month's ending balance.</td><td>Open the Reconcile Discrepancy Report in QuickBooks Online.</td></tr>"
   "</tbody></table>"),
  ("Why does the bank feed create duplicates?",
   "<p>Intuit says duplicates in QuickBooks Online can happen if you reconnect an account, import a file that overlaps with your bank feed, add a downloaded transaction instead of matching it, or record the same sale in two different ways. A bill and an expense entered for the same purchase, or the same account connected twice, cause it too.</p>"
   "<p>First check your bank statement: if a charge appears there twice, it really happened twice. If it's only once on the statement, exclude the extra copy while it's still in the For review tab. Intuit warns that if you delete a downloaded transaction instead, QuickBooks Online will download it again, and that disconnecting and reconnecting an account downloads past transactions again, which creates more duplicates. If one copy is already reconciled, keep that one.</p>"),
  ("How does a reconciliation find the gap?",
   "<p>Reconciling means checking your books against the bank statement for the same period. In QuickBooks Online, you enter the statement's ending balance and ending date, then check off the matching transactions. Intuit says that when the difference reaches $0.00, your account is balanced. Make sure all transactions for the statement period are added and categorized first, and Intuit recommends doing this every month after you get your statement.</p>"
   "<p>If the difference won't reach $0.00, first check that you typed the ending balance and date correctly. Avoid letting QuickBooks Online create an adjusting entry to force it: Intuit says it's usually best to resolve the difference instead, and to talk to your accountant before adjusting. If your books are several months behind, our answer on <a href=\"/answers/how-to-catch-up-on-bookkeeping/\">how to catch up on months of bookkeeping</a> covers reconciling oldest month first. To learn the do-it-yourself method, BookByte's guide on <a href=\"https://bookbytellc.com/bookkeeping/do-your-own-bookkeeping/\">how to do your own bookkeeping when you're self-employed</a> walks through it.</p>"),
  ("What if the beginning balance is wrong?",
   "<p>The beginning balance on a reconciliation should match the ending balance of your last reconciliation. Intuit says QuickBooks Online won't let you continue until you account for the difference. The usual causes Intuit lists: an incorrect opening balance when the account was set up, or a reconciled transaction that was later edited, deleted, voided, moved or unreconciled.</p>"
   "<ul><li><strong>First reconciliation won't balance:</strong> Intuit says this is often an incorrect opening balance. QuickBooks Online sets it from the real-world account balance on the day you started tracking, so compare it with your bank's balance for that day and correct it.</li>"
   "<li><strong>Later reconciliations:</strong> open the Reconcile Discrepancy Report and work through each changed transaction. Check the audit log for deleted or voided transactions.</li></ul>"
   "<p>Intuit's advice is to fix only changes made in error and to ask your accountant if you're unsure. Undoing a past reconciliation affects every month after it.</p>"),
  ("Example: a 5-person web agency off by $2,150",
   "<p>These are made-up numbers to show how the search works, not a real client.</p>"
   "<ul><li>On October 31, the bank statement ending balance is $18,400, but QuickBooks Online shows $16,250 for the same account: a $2,150 gap (made-up numbers).</li>"
   "<li>A $900 check to a freelancer, written October 29, is in the books but hasn't been cashed yet, so the bank hasn't subtracted it. That's timing, not an error, and explains $900 of the gap (made-up numbers).</li>"
   "<li>The books are still $1,250 lower than the bank. During the reconciliation, the owner finds a $1,250 client deposit on October 15 that was never added from the bank feed (made-up numbers).</li>"
   "<li>After adding it, QuickBooks Online shows $17,500. Add back the $900 uncleared check and you get $18,400, matching the statement, and the reconciliation difference is $0.00 (made-up numbers).</li></ul>"
   "<p>The lesson: account for timing items first, then look at what's left. A leftover gap that equals one exact amount usually points to a single missing or duplicated transaction.</p>"),
 ],
 "help": "<p>It's time to get help when a reconciliation won't reach $0.00 after an hour of searching, when the beginning balance is off and you don't know which past change caused it, or when you haven't reconciled in months. At that point every report you read may be wrong. <a href=\"/monthly-bookkeeping/\">Computatio's Monthly Books</a> reconciles each bank and credit card account every month, and a person reviews and signs off on every account.</p>",
 "service": "monthly",
 "faq": [
  ("Should my QuickBooks balance ever match my bank balance exactly?", "Only when nothing is in transit. On the statement date, after reconciling, the cleared balance in QuickBooks Online should equal the statement's ending balance; uncleared checks and deposits explain any remaining difference."),
  ("Is it OK to let QuickBooks make an adjustment to balance?", "It's usually better to find the cause. Intuit says it's usually best to resolve the difference and to talk to your accountant before creating an adjusting entry."),
  ("Should I delete duplicate transactions from the bank feed?", "Exclude them while they're in the For review tab instead. Intuit says a deleted downloaded transaction will download again."),
  ("How often should I reconcile?", "Every month, for every bank and credit card account, after the statement arrives. Small gaps are much easier to find one month at a time."),
  ("Can I use my personal account for some business expenses?", "The IRS says you should keep your business account separate from your personal checking account. Mixing them makes every reconciliation harder."),
 ],
 "sources": [
  ("Intuit: Reconcile an account in QuickBooks Online", "https://quickbooks.intuit.com/learn-support/en-us/help-article/statement-reconciliation/reconcile-account-quickbooks-online/L3XzsllsK_US_en_US"),
  ("Intuit: Fix duplicate transactions in QuickBooks Online bank feeds", "https://quickbooks.intuit.com/learn-support/en-us/help-article/duplicate-transactions/fix-duplicate-transactions-quickbooks-online-bank-feeds/L1fjxl88f_US_en_US"),
  ("Intuit: Fix beginning balance issues when reconciling in QuickBooks Online", "https://quickbooks.intuit.com/learn-support/en-us/help-article/statement-reconciliation/fix-issues-accounts-reconciled-past-quickbooks/L8lx6PQQ5_US_en_US"),
  ("Intuit: Fix issues the first time you reconcile an account in QuickBooks Online", "https://quickbooks.intuit.com/learn-support/en-us/help-article/banking/fix-issues-first-time-reconcile-account-quickbooks/L1aksm3QU_US_en_US"),
  ("IRS Publication 583, Starting a Business and Keeping Records", "https://www.irs.gov/publications/p583"),
 ],
},
{
 "slug": "agency-cash-flow-slow-paying-clients",
 "published": "2026-12-01", "updated": "2026-12-01",
 "question": "How do I manage cash flow when clients pay late?",
 "title": "Managing Cash Flow When Clients Pay Late | Computatio",
 "desc": "Keep a 13-week cash view of expected collections and bills, check who owes you weekly, and use terms, deposits and reminders so late payers can't stall payroll.",
 "answer": "To manage cash flow when clients pay late, keep a rolling 13-week cash view that starts with today's bank balance, adds the invoices you realistically expect to collect each week and subtracts payroll, contractors and bills, then check it against your accounts receivable aging report every week. Then shorten the gap at the source: clear payment terms on every invoice, deposits or retainers before work starts, and automatic reminders so no overdue invoice goes unnoticed.",
 "sections": [
  ("Why does a profitable agency still run short of cash?",
   "<p>Profit and cash are measured at different times. Your profit and loss report can show a good month because you sent the invoices, while the money won't reach your bank for 30 or 60 days. Meanwhile payroll, freelancers and software subscriptions go out on schedule.</p>"
   "<p>So an agency that grows fast or lands a slow-paying client can be profitable on paper and short of cash in practice. If you aren't sure the profit is real in the first place, start with <a href=\"/answers/is-my-agency-profitable/\">how to know if your agency is actually profitable</a>.</p>"),
  ("What is a 13-week cash view and how do I build one?",
   "<p>A 13-week cash view is a simple week-by-week table covering about one quarter. Thirteen weeks is long enough to see a slow client's invoice land or not land, and short enough to estimate honestly. The Small Business Administration describes cash flow projections as one way to keep track of your capital, and lists available cash and accounts receivable among the things someone in the business must manage.</p>"
   "<table><thead><tr><th>Row</th><th>What goes in it</th><th>Where it comes from</th></tr></thead><tbody>"
   "<tr><td>Starting cash</td><td>Bank balance at the start of the week</td><td>Week 1: today's reconciled bank balance. Later weeks: last week's ending cash.</td></tr>"
   "<tr><td>Cash in</td><td>Invoices you expect to collect that week, plus retainers and deposits</td><td>Open invoices, moved to the week each client usually pays, not the due date</td></tr>"
   "<tr><td>Payroll and contractors</td><td>Salaries, payroll taxes, freelancer payments</td><td>Payroll schedule and contractor agreements</td></tr>"
   "<tr><td>Other cash out</td><td>Rent, software, loan payments, estimated taxes, owner pay</td><td>Recurring bills and your calendar of due dates</td></tr>"
   "<tr><td>Ending cash</td><td>Starting cash + cash in &minus; cash out</td><td>Calculated; becomes next week's starting cash</td></tr>"
   "</tbody></table>"
   "<p>The key habit: put each invoice in the week you actually expect the money, based on that client's history. A client who always pays 20 days late goes 20 days after the due date. The view only works if the starting balance is real, so reconcile first; see <a href=\"/answers/bank-balance-doesnt-match-quickbooks/\">why your bank balance doesn't match QuickBooks</a>.</p>"),
  ("How do I see who owes me and how late they are?",
   "<p>Run an accounts receivable aging report every week. In QuickBooks Online, Intuit says the A/R aging summary shows total outstanding balances and how long they're past due, and the detail version shows which customers have past due balances and how long each transaction is past due. You'll find both under Reports, Standard reports, in the &ldquo;Who owes you&rdquo; section.</p>"
   "<p>Read it from the oldest column first. The oldest balances are the least likely to come in on their own and the most worth a phone call.</p>"),
  ("What can I change so clients pay sooner?",
   "<p>Most of the fix happens before the invoice is late. Pick the few changes that fit your clients and apply them to new work first.</p>"
   "<ul><li><strong>State terms on every invoice.</strong> &ldquo;Net 30&rdquo; means payment is expected 30 days after the invoice. Put the due date in writing and match it to your contract.</li>"
   "<li><strong>Take a deposit or retainer.</strong> Ask for part of a project fee before work starts, or bill ongoing work monthly in advance.</li>"
   "<li><strong>Invoice on a schedule.</strong> QuickBooks Online lets you create recurring invoice templates, including scheduled ones that QuickBooks creates automatically, so monthly retainers go out on the same day every month.</li>"
   "<li><strong>Turn on reminders.</strong> Intuit says QuickBooks Online can send automatic reminders up to 90 days before or after the due date, with second and third reminders if you need them. Reminders only go out for invoices you've already emailed from QuickBooks Online.</li>"
   "<li><strong>Make paying easy.</strong> Include a payment link or clear bank details on every invoice.</li></ul>"),
  ("Example: a 7-person marketing agency with one slow client",
   "<p>These are made-up numbers to show how the cash view works, not a real client.</p>"
   "<ul><li>The agency starts week 1 with $42,000 in the bank. Other clients pay about $10,000 a week. Payroll of $28,000 goes out in weeks 1 and 3, and contractors and software cost about $6,000 a week (made-up numbers).</li>"
   "<li>Its largest client has a $30,000 invoice on net 60 terms, due in week 2. The aging report shows this client's past invoices were paid about two weeks late (made-up numbers).</li>"
   "<li>With the invoice placed on its due date, week 3 ends at $28,000. Moved two weeks later, to week 4, where this client actually tends to pay, week 3 ends at &minus;$2,000 in a payroll week: $42,000 + $30,000 collected from other clients &minus; $56,000 payroll &minus; $18,000 contractors and software (made-up numbers).</li>"
   "<li>The owner calls the client that week, asks for a partial payment of $15,000, and switches the client's next statement of work to monthly billing in advance (made-up numbers).</li></ul>"
   "<p>Nothing about the agency's profit changed. What changed is that the owner saw the gap three weeks early instead of the night before payroll.</p>"),
  ("What should I check every month?",
   "<p>Once a month, after your accounts are reconciled, look at a few numbers side by side. Watch the trend, not just one month.</p>"
   "<ul><li>Total past due on the A/R aging summary, and whether it grew.</li>"
   "<li>Which clients appear in the oldest columns more than once.</li>"
   "<li>The lowest ending cash week in your 13-week view, compared with one payroll.</li>"
   "<li>Whether the view you made a month ago was close to what actually happened. If not, adjust when you expect each client to pay.</li></ul>"
   "<p>If a slow payer is a large share of your revenue, or you're considering a line of credit to cover gaps, talk it through with a financial professional who can see your full situation.</p>"),
 ],
 "help": "<p>It's time to get help when you can't say on Monday how much cash you'll have in three weeks, when your books are too far behind to trust the aging report, or when chasing invoices eats hours you should spend on clients. A weekly cash view only works on top of books that are reconciled every month. <a href=\"/monthly-bookkeeping/\">Computatio's Monthly Books</a> keeps them that way, and a person reviews and signs off on every account.</p>",
 "service": "monthly",
 "faq": [
  ("What's the difference between profit and cash flow?", "Profit is income minus expenses for a period. Cash flow is the money that actually moved in and out of your bank, which can lag profit by weeks when clients pay late."),
  ("How often should I update a 13-week cash view?", "Once a week works for most small agencies. Replace the oldest week with actual numbers and add a new week at the end."),
  ("Can QuickBooks Online chase late invoices for me?", "It can send automatic reminders before or after the due date, according to Intuit, but only for invoices you emailed from QuickBooks Online. A phone call is still often what gets a large overdue invoice paid."),
  ("Should I ask agency clients for a deposit?", "Many service businesses do, especially for project work. Whether it fits depends on your clients and contracts, so apply it to new work first."),
  ("Which report shows who owes me money?", "The accounts receivable aging report. In QuickBooks Online it's under Reports, in the &ldquo;Who owes you&rdquo; section."),
 ],
 "sources": [
  ("Intuit: Run an accounts receivable aging report in QuickBooks", "https://quickbooks.intuit.com/learn-support/en-us/help-article/accounts-receivable-reports/run-accounts-receivable-aging-report/L4N7PC2hg_US_en_US"),
  ("Intuit: Send invoice reminders automatically or manually in QuickBooks Online", "https://quickbooks.intuit.com/learn-support/en-us/help-article/invoicing/send-invoice-reminders-automatically-manually/L84cQjpxo_US_en_US"),
  ("Intuit: Create recurring invoices and other transactions in QuickBooks Online", "https://quickbooks.intuit.com/learn-support/en-us/help-article/recurring-transactions/create-recurring-transactions-quickbooks-online/L3WoKX2R8_US_en_US"),
  ("U.S. Small Business Administration: Manage your finances", "https://www.sba.gov/business-guide/manage-your-business/manage-your-finances"),
 ],
},
{
 "slug": "when-to-stop-doing-your-own-books",
 "published": "2026-12-03", "updated": "2026-12-03",
 "question": "When should a small business owner stop doing their own books?",
 "title": "When to Stop Doing Your Own Books | Computatio",
 "desc": "Stop doing your own books when you're 2+ months behind, mixing business and personal spending, can't say if you're profitable, or the hours cost more than help.",
 "answer": "Most small business owners should stop doing their own books when they fall two or more months behind, mix business and personal spending in the same accounts, or can't answer \"did we make money last month?\" from their own reports. A simple test: if the hours you spend on bookkeeping each month, multiplied by what an hour of your client work is worth, cost more than paying someone, it's time to hand it off.",
 "sections": [
  ("What are the clearest signs I've outgrown doing my own books?",
   "<p>The signs are practical, not about the size of your business. If two or more of these are true, doing the books yourself is probably costing you more than it saves.</p>"
   "<table><thead><tr><th>Sign</th><th>What it looks like</th><th>Why it matters</th></tr></thead><tbody>"
   "<tr><td>You're 2+ months behind</td><td>Bank accounts haven't been reconciled since late summer</td><td>Each late month makes the next one harder to catch up</td></tr>"
   "<tr><td>Personal and business money are mixed</td><td>Groceries on the business card, client payments into a personal account</td><td>You can't tell what's deductible without sorting every line</td></tr>"
   "<tr><td>You can't answer the profit question</td><td>You check the bank balance instead of a profit and loss report</td><td>Decisions on hiring, pricing and owner pay become guesses</td></tr>"
   "<tr><td>Tax time is a scramble</td><td>Your tax preparer asks for months of fixes every spring</td><td>You pay twice: once in your time, once in rushed fixes</td></tr>"
   "<tr><td>The hours keep growing</td><td>Bookkeeping takes evenings or weekends every month</td><td>That time comes out of client work or rest</td></tr>"
   "</tbody></table>"
   "<p>If you're already several months behind, start with <a href=\"/answers/how-to-catch-up-on-bookkeeping/\">how to catch up on months of bookkeeping before taxes</a>.</p>"),
  ("What do my books actually need to do?",
   "<p>The IRS says everyone in business must keep records. It lists what good records help you do: monitor the progress of your business, prepare your financial statements, identify sources of your income, keep track of deductible expenses and your basis in property, prepare your tax returns, and support items reported on them. In IRS Publication 583, the IRS adds that your records must support the income, expenses and credits you report.</p>"
   "<p>The U.S. Small Business Administration makes a similar point from the operating side. It says someone in the business should manage accounts receivable, accounts payable, available cash, bank reconciliation and payroll. If nobody is doing those things on a regular schedule, the books aren't doing their job, no matter who is supposed to be keeping them.</p>"),
  ("How do I work out what my own bookkeeping time costs?",
   "<p>Use three numbers: the hours you spend on the books in a typical month, including catching up and fixing mistakes; what an hour of your client work brings in; and what it would cost to hand the work off. Multiply the first two and compare the result with the third.</p>"
   "<p>Be honest about the hours. Count the time spent searching for receipts, answering your tax preparer's questions and redoing months that didn't reconcile, not just the time spent typing in transactions. For a reference point on wages, the Bureau of Labor Statistics reports that the median pay for bookkeeping, accounting and auditing clerks was $24.36 per hour, or $50,670 per year, in May 2025. That is the wage of an employee, before payroll taxes and benefits, not the price of a bookkeeping service.</p>"),
  ("Example: a 5-person web design studio",
   "<p>These are made-up numbers to show the math, not a real client.</p>"
   "<ul><li>The owner bills clients at $150 an hour and could fill more hours with client work (made-up numbers).</li>"
   "<li>Bookkeeping takes about 6 hours a month, plus a 2-day catch-up before taxes each spring, about 16 more hours a year. That averages roughly 7.3 hours a month (made-up numbers).</li>"
   "<li>7.3 hours &times; $150 = about $1,100 a month of client work the owner isn't doing (made-up numbers).</li>"
   "<li>The books are 3 months behind, and the owner can't say whether the studio's largest client is profitable (made-up numbers).</li></ul>"
   "<p>In this example, any reliable service that costs less than about $1,100 a month and keeps the books current pays for itself in client hours alone. The math changes if the owner couldn't actually fill those hours with paid work, which is why the hourly value should be what you'd really earn, not your rate card.</p>"),
  ("What if I want to keep doing the books myself?",
   "<p>That can work, especially for a single-owner business with simple finances. It works best with a fixed routine: one business bank account and one business card, transactions categorized every week, and every account reconciled to its statement every month. If the reconciliation won't balance, see <a href=\"/answers/bank-balance-doesnt-match-quickbooks/\">why your bank balance doesn't match QuickBooks</a>.</p>"
   "<p>BookByte's guide on <a href=\"https://bookbytellc.com/bookkeeping/do-your-own-bookkeeping/\">how to do your own bookkeeping when you're self-employed</a> walks through the do-it-yourself method step by step. Set a check-in date: if you're behind again in three months, the routine isn't holding.</p>"),
  ("What kind of help should I look for?",
   "<p>The SBA suggests considering a bookkeeper or an online service, and says a bookkeeper can provide basic day-to-day functions at a lower cost. For most small agencies and service businesses, the work that matters is monthly: categorizing every transaction, reconciling every account to its statement, and a short set of reports you can read.</p>"
   "<p>Ask any provider what happens each month, who reviews the work, how they handle transactions they can't identify, and what you get at the end. Tax questions specific to your situation, like entity choice or what you can deduct, are worth taking to a tax professional who can see your full picture.</p>"),
 ],
 "help": "<p>You've outgrown doing your own books when you're two or more months behind, can't say whether last month was profitable, or the hours cost more than the help would. <a href=\"/monthly-bookkeeping/\">Computatio's Monthly Books</a> keeps every account categorized and reconciled each month for $500 a month (up to 2 bank accounts and 2 credit cards), and a person reviews and signs off on every account.</p>",
 "service": "monthly",
 "faq": [
  ("Is there a revenue level where I should hire a bookkeeper?", "No official rule sets one. The better test is whether your books are current, separated from personal spending, and able to tell you if you're profitable."),
  ("Do I legally have to have a bookkeeper?", "No. The IRS says everyone in business must keep records that support the income, expenses and credits on your return, but it doesn't say who has to keep them."),
  ("How far behind is too far behind?", "Two or more months behind is a common warning sign, because each unreconciled month makes the next harder to check and errors carry forward."),
  ("Can bookkeeping software replace a bookkeeper?", "Software can import and suggest categories for transactions, but someone still has to review them, reconcile each account and fix what doesn't match."),
 ],
 "sources": [
  ("IRS: Why should I keep records?", "https://www.irs.gov/businesses/small-businesses-self-employed/why-should-i-keep-records"),
  ("IRS: Publication 583, Starting a Business and Keeping Records", "https://www.irs.gov/publications/p583"),
  ("U.S. Bureau of Labor Statistics: Bookkeeping, Accounting, and Auditing Clerks", "https://www.bls.gov/ooh/office-and-administrative-support/bookkeeping-accounting-and-auditing-clerks.htm"),
  ("U.S. Small Business Administration: Manage your finances", "https://www.sba.gov/business-guide/manage-your-business/manage-your-finances"),
 ],
},
{
 "slug": "bookkeeper-vs-software-vs-ai-bookkeeping",
 "published": "2026-12-08", "updated": "2026-12-08",
 "question": "Bookkeeper, software or AI bookkeeping: which is right for a small agency?",
 "title": "Bookkeeper vs. Software vs. AI Bookkeeping | Computatio",
 "desc": "Software alone fits an owner with time and simple books. AI speeds up categorizing. A bookkeeper or service fits when no one reviews and reconciles monthly.",
 "answer": "For most small agencies, the right choice depends on who will review and reconcile the books every month: software alone (about $38 to $140 a month for QuickBooks Online, as of December 2026) works only if someone on your team does that work, and AI features speed up categorizing but don't replace the review. If nobody has the time or skill to reconcile each account to its statement every month, a bookkeeper or a monthly bookkeeping service is usually the better fit.",
 "sections": [
  ("How do the three options compare?",
   "<p>The three options aren't really separate. Almost every bookkeeper works inside software, and most software now includes AI features. The real question is who does the monthly work and who checks it.</p>"
   "<table><thead><tr><th>Option</th><th>What you pay</th><th>Your time each month</th><th>Who reviews the work</th></tr></thead><tbody>"
   "<tr><td>Software alone (QuickBooks Online or Xero)</td><td>QuickBooks Online: $38 to $140 a month for Simple Start to Plus. Xero: $27 to $97 a month for Early to Established (regular prices, as of December 2026).</td><td>All of it: categorizing, reconciling, fixing errors</td><td>You</td></tr>"
   "<tr><td>Software with AI features</td><td>Included in or added to the software subscription</td><td>Less time categorizing, same time reviewing and reconciling</td><td>You, checking what the AI suggested</td></tr>"
   "<tr><td>In-house bookkeeper (employee)</td><td>Median pay of $24.36 an hour for bookkeeping clerks in May 2025 (BLS), plus payroll taxes and benefits, plus software</td><td>Managing and answering questions</td><td>The bookkeeper, then you</td></tr>"
   "<tr><td>Outside bookkeeper or service</td><td>A monthly or hourly fee set by the provider, plus software</td><td>Answering questions and reading reports</td><td>The provider, then you</td></tr>"
   "</tbody></table>"
   "<p>Accuracy depends less on the option than on whether every account is reconciled to its bank or card statement every month. Any option that skips that step will drift.</p>"),
  ("What does bookkeeping software cost on its own?",
   "<p>As of December 2026, Intuit lists QuickBooks Online at regular prices of $38 a month for Simple Start (1 user), $85 for Essentials (3 users), $140 for Plus (5 users) and $340 for Advanced (25 users), and its pricing page has offered discounts for the first 3 months. Xero lists its US plans at $27 a month for Early, which is limited to 20 invoices and 5 bills, $59 for Growing and $97 for Established, and says it charges no per-user license fees.</p>"
   "<p>For a 2- to 15-person agency, the subscription is the small part of the cost. The larger part is the hours someone spends keeping the books current each month.</p>"),
  ("What can AI bookkeeping actually do?",
   "<p>AI in bookkeeping mostly means faster sorting. Intuit says the AI in QuickBooks Online categorizes expenses, and Xero lists auto-reconcile for transactions on its Growing and Established plans (a $5-a-month add-on on Early, as of December 2026). The Bureau of Labor Statistics notes that software has already automated many tasks that bookkeeping clerks used to do.</p>"
   "<p>What AI doesn't remove is responsibility. The IRS says taxpayers are ultimately responsible for all the information on their federal income tax return, no matter who or what prepared the numbers behind it. So someone still has to check that each category is right, that personal spending stays out of business expenses, and that the books match the bank. If you want to try a do-it-yourself setup first, BookByte's guide on <a href=\"https://bookbytellc.com/bookkeeping/do-your-own-bookkeeping/\">how to do your own bookkeeping when you're self-employed</a> walks through the method.</p>"),
  ("When does hiring a bookkeeper make sense?",
   "<p>A person makes sense when nobody on your team can reliably do the monthly review: reconciling each account, questioning odd transactions and catching mistakes before tax time. The IRS says good records help you monitor the progress of your business, prepare financial statements and support the items on your tax return. If your books aren't doing those things today, more software won't fix that on its own.</p>"
   "<p>For most small agencies, a full-time employee is more than the work needs. An outside bookkeeper or a monthly service gives you the review without a salary. If you're unsure whether you've reached that point, see <a href=\"/answers/when-to-stop-doing-your-own-books/\">when to stop doing your own books</a>.</p>"),
  ("Example: a 7-person marketing agency choosing an option",
   "<p>These are made-up numbers to show the comparison, not a real client.</p>"
   "<ul><li>The agency has 1 checking account and 2 credit cards, with about 150 transactions a month (made-up numbers).</li>"
   "<li>The owner spends about 8 hours a month on the books in QuickBooks Online Essentials at $85 a month, and bills clients at $125 an hour (made-up numbers, except the Intuit list price).</li>"
   "<li>Turning on AI categorization cuts categorizing time from 5 hours to 2, but reconciling and fixing errors still take 3 hours, so the owner now spends about 5 hours a month (made-up numbers).</li>"
   "<li>5 hours &times; $125 = $625 a month of client work the owner isn't doing, before counting the months that fall behind (made-up numbers).</li></ul>"
   "<p>In this example, AI saves real time, but the owner is still the reviewer. The agency should compare that $625 of owner time, plus the risk of falling behind, with what an outside bookkeeper would charge to do the review.</p>"),
 ],
 "help": "<p>You've outgrown software alone when nobody reconciles every account each month, the books fall behind, or you can't say whether last month was profitable. <a href=\"/monthly-bookkeeping/\">Computatio's Monthly Books</a> uses software and AI to do the sorting, and a person reviews and signs off on every account, for $500 a month (up to 2 bank accounts and 2 credit cards).</p>",
 "service": "monthly",
 "faq": [
  ("Can AI do my bookkeeping without a person checking it?", "AI can suggest categories and matches, but the IRS holds taxpayers responsible for everything on their return, so a person should still review the books and reconcile each account."),
  ("Is QuickBooks Online or Xero cheaper for a small agency?", "At regular prices as of December 2026, Xero's plans run $27 to $97 a month and QuickBooks Online's run $38 to $340 a month; the better fit depends on the features and users you need."),
  ("How much does an in-house bookkeeper cost?", "The Bureau of Labor Statistics reports median pay of $50,670 a year for bookkeeping, accounting and auditing clerks in May 2025, before payroll taxes and benefits."),
  ("Do I still need software if I hire a bookkeeper?", "Usually yes. Most bookkeepers work in QuickBooks Online or Xero, so you'll keep paying the subscription either way."),
 ],
 "sources": [
  ("Intuit: QuickBooks Online pricing", "https://quickbooks.intuit.com/pricing/"),
  ("Xero: US pricing plans", "https://www.xero.com/us/pricing-plans/"),
  ("U.S. Bureau of Labor Statistics: Bookkeeping, Accounting, and Auditing Clerks", "https://www.bls.gov/ooh/office-and-administrative-support/bookkeeping-accounting-and-auditing-clerks.htm"),
  ("IRS: Tips for choosing a tax professional", "https://www.irs.gov/newsroom/tips-for-choosing-a-tax-professional"),
  ("IRS: Why should I keep records?", "https://www.irs.gov/businesses/small-businesses-self-employed/why-should-i-keep-records"),
 ],
},
{
 "slug": "year-end-bookkeeping-checklist",
 "published": "2026-12-10", "updated": "2026-12-10",
 "question": "What should a small business do to close its books at year-end?",
 "title": "How to Close Your Books at Year-End | Computatio",
 "desc": "Reconcile every account through December 31, review who owes you and whom you owe, collect W-9s for 1099s, record equipment and owner draws, then lock the year.",
 "answer": "To close your books at year-end, reconcile every bank, credit card and loan account through its December 31 statement, review unpaid invoices and bills, and make sure every contractor you paid $2,000 or more in 2026 has a Form W-9 on file for the Form 1099-NEC due by February 1, 2027. Then record equipment purchases and owner draws correctly, review your profit and loss report and balance sheet, and lock the year so nothing changes after your tax preparer sees it.",
 "sections": [
  ("What's on a year-end bookkeeping checklist?",
   "<p>Year-end close is the same monthly routine done for December, plus a few once-a-year checks. Work through the list in order, because each step depends on the one before it.</p>"
   "<table><thead><tr><th>Step</th><th>What you do</th><th>When</th></tr></thead><tbody>"
   "<tr><td>1. Reconcile every account</td><td>Match each bank, credit card and loan account to its statement through December 31.</td><td>As soon as December statements arrive</td></tr>"
   "<tr><td>2. Review receivables</td><td>Check every unpaid client invoice. Follow up, or write off what you truly won't collect.</td><td>Late December</td></tr>"
   "<tr><td>3. Review payables</td><td>Check unpaid bills and make sure each one is recorded once.</td><td>Late December</td></tr>"
   "<tr><td>4. Contractor check</td><td>List contractors paid $2,000 or more in 2026 and collect any missing Forms W-9.</td><td>Before mid-January</td></tr>"
   "<tr><td>5. Equipment and owner draws</td><td>Record equipment bought this year and move personal spending to owner draws.</td><td>Early January</td></tr>"
   "<tr><td>6. Review and lock</td><td>Read the profit and loss report and balance sheet, then set a closing date.</td><td>Once steps 1 to 5 are done</td></tr>"
   "</tbody></table>"),
  ("How do I make sure the numbers are right?",
   "<p>Reconciling is the step that proves the books match reality. For each account, compare the transactions in QuickBooks Online or Xero with the December statement until the difference is $0.00. If an account won't balance, see <a href=\"/answers/bank-balance-doesnt-match-quickbooks/\">why your bank balance doesn't match QuickBooks</a>. If several months were never reconciled, start with <a href=\"/answers/how-to-catch-up-on-bookkeeping/\">how to catch up on months of bookkeeping</a> before you close the year.</p>"
   "<p>Then look at what's still open. Your accounts receivable report should list only invoices clients still owe, and your accounts payable report only bills you still owe. Old items on either list are often payments that were recorded twice or never matched to the invoice.</p>"),
  ("What do I need for my contractors' 1099s?",
   "<p>For payments made in 2026, the IRS instructions say to report nonemployee compensation of $2,000 or more on Form 1099-NEC. The IRS says you must send Form 1099-NEC to the contractor and file it with the IRS by January 31. When the due date falls on a weekend, it moves to the next business day, and January 31, 2027 is a Sunday, so the deadline for 2026 forms is Monday, February 1, 2027.</p>"
   "<ul><li>Ask each contractor for a Form W-9, which the IRS says is used to request the payee's correct name and taxpayer identification number. The IRS suggests keeping W-9s for four years.</li>"
   "<li>Payments to a corporation, including an LLC taxed as a C or S corporation, generally don't need a Form 1099-NEC. Payments to attorneys are an exception.</li>"
   "<li>You can e-file Forms 1099 for free through the IRS Information Returns Intake System (IRIS). If you have 10 or more information returns, the IRS requires you to file them electronically.</li></ul>"
   "<p>Collect W-9s in December, not the last week of January, when contractors are slow to reply.</p>"),
  ("How do I handle equipment and owner draws?",
   "<p>Equipment such as laptops and cameras may be expensed or recorded as an asset, depending on the cost and the rules you use. Under the IRS de minimis safe harbor, a business without audited or SEC-filed financial statements can deduct amounts up to $2,500 per invoice or item, if it had a policy for this in place at the beginning of the tax year and attaches an election statement to its tax return. Ask your tax preparer whether that election fits your business before you record large purchases.</p>"
   "<p>Owner draws are not expenses. Anything personal paid from a business account should sit in an owner's draw or distribution account, not in office supplies or meals. This one fix often changes the profit number your tax return is built on.</p>"),
  ("Example: a 4-person design studio closing 2026",
   "<p>These are made-up numbers to show the process, not a real client.</p>"
   "<ul><li>The studio has 1 checking account, 1 credit card and 1 equipment loan. All 3 are reconciled through December 31; the card had a $214 duplicate from the bank feed, which was deleted (made-up numbers).</li>"
   "<li>Accounts receivable shows $18,400 open. $3,000 of that is a client payment that was recorded as a deposit but never matched to its invoice, so the real balance owed is $15,400 (made-up numbers).</li>"
   "<li>The studio paid 3 contractors: $9,600, $2,450 and $1,200. The first two crossed $2,000, so the owner requests W-9s from both in December (made-up numbers).</li>"
   "<li>A $1,900 laptop and a $640 monitor were bought in 2026, and $1,150 of personal purchases on the card are moved to owner draws (made-up numbers).</li></ul>"
   "<p>After these fixes, the profit and loss report and balance sheet go to the tax preparer, and the owner locks December 31 so nothing shifts afterward.</p>"),
  ("How do I lock the year when I'm done?",
   "<p>In QuickBooks Online, an admin can set a closing date under Settings, Account and settings, Advanced, Accounting, and can add a closing date password. Intuit's help page says the Exceptions to Closing Date report shows changes made after you close your books, so you can see if anything was edited later.</p>"
   "<p>Once the year is locked, export the profit and loss report and balance sheet for your tax preparer. Questions about what you can deduct or how much to pay are worth taking to a tax professional who knows your situation.</p>"),
 ],
 "help": "<p>If December statements arrive and several months still aren't reconciled, or you can't say which contractors crossed $2,000, the year-end close will take longer than it should. <a href=\"/monthly-bookkeeping/\">Computatio's Monthly Books</a> reconciles every account each month for $500 a month (up to 2 bank accounts and 2 credit cards), so year-end is one more month, and a person reviews and signs off on every account.</p>",
 "service": "monthly",
 "faq": [
  ("When is the 2026 Form 1099-NEC due?", "The IRS due date is January 31, which moves to Monday, February 1, 2027, because January 31, 2027 falls on a Sunday."),
  ("Do I send a 1099-NEC to a contractor I paid $1,500 in 2026?", "Not for nonemployee compensation: the IRS instructions set the 2026 Form 1099-NEC threshold at $2,000 or more."),
  ("Do I have to close my books in QuickBooks Online?", "No rule requires a closing date, but setting one, with a password, keeps last year's numbers from changing after you've given them to your tax preparer."),
  ("Can I do year-end close in January?", "Yes. Reconciling needs the December 31 statements, which usually arrive in early January, but start contractor W-9s and receivables review in December."),
 ],
 "sources": [
  ("IRS: Instructions for Forms 1099-MISC and 1099-NEC", "https://www.irs.gov/instructions/i1099mec"),
  ("IRS: Forms and associated taxes for independent contractors", "https://www.irs.gov/businesses/small-businesses-self-employed/forms-and-associated-taxes-for-independent-contractors"),
  ("IRS: E-file information returns with IRIS", "https://www.irs.gov/filing/e-file-information-returns-with-iris"),
  ("IRS: Tangible property final regulations", "https://www.irs.gov/businesses/small-businesses-self-employed/tangible-property-final-regulations"),
  ("Intuit: Edit your closed books in QuickBooks", "https://quickbooks.intuit.com/learn-support/en-us/help-article/customer-company-settings/edit-closed-books/L76xHuaZ5_US_en_US"),
 ],
},
{
 "slug": "how-much-does-a-bookkeeper-cost",
 "published": "2026-12-15", "updated": "2026-12-15",
 "question": "How much does a bookkeeper cost for a small business?",
 "title": "How Much Does a Bookkeeper Cost? | Computatio",
 "desc": "An employed bookkeeper earned a median $24.36 an hour in May 2025 (BLS). Outside bookkeepers charge hourly or a flat monthly fee based on accounts and volume.",
 "answer": "No official price list exists for bookkeeping services, but a useful benchmark is the median wage the U.S. Bureau of Labor Statistics reports for bookkeeping clerks: $24.36 an hour, or $50,670 a year, in May 2025, before payroll taxes and benefits. Outside bookkeepers usually charge by the hour or a flat monthly fee, and the price depends mostly on how many accounts and transactions you have and how far behind your books are.",
 "sections": [
  ("How do bookkeepers charge?",
   "<p>There are four common ways to pay for bookkeeping, and most quotes fit one of them. Hourly billing suits small or irregular jobs. A flat monthly fee suits ongoing work, because you know the cost in advance.</p>"
   "<table><thead><tr><th>Pricing model</th><th>How the price is set</th><th>Best for</th></tr></thead><tbody>"
   "<tr><td>Hourly</td><td>Hours worked times an hourly rate</td><td>Small or one-off jobs, occasional help</td></tr>"
   "<tr><td>Flat monthly fee</td><td>A set price for a defined scope, often based on number of accounts or monthly transactions</td><td>Ongoing monthly bookkeeping</td></tr>"
   "<tr><td>One-time cleanup</td><td>A project price to catch up months that were never done</td><td>Books that are behind before monthly work starts</td></tr>"
   "<tr><td>In-house employee</td><td>Wages plus payroll taxes and benefits; the BLS median was $50,670 a year in May 2025</td><td>Businesses with a full-time workload</td></tr>"
   "</tbody></table>"
   "<p>Software vendors price their own bookkeeping services in similar ways. Intuit says its Intuit Experts bookkeeping service is priced on your company's average expenses in QuickBooks, reassessed every three months, with a flat cleanup and setup fee in the first month.</p>"),
  ("What makes a bookkeeper cost more or less?",
   "<p>Price follows the amount of work. The main drivers are how many bank, credit card and loan accounts must be reconciled each month, how many transactions run through them, and how far behind the books are when the work starts.</p>"
   "<ul><li><strong>Accounts:</strong> each account adds a monthly reconciliation.</li>"
   "<li><strong>Transactions:</strong> more transactions mean more categorizing and more questions.</li>"
   "<li><strong>Catch-up work:</strong> months that were never reconciled are usually quoted separately as cleanup. See <a href=\"/answers/how-to-catch-up-on-bookkeeping/\">how to catch up on months of bookkeeping</a>.</li>"
   "<li><strong>Extras:</strong> payroll, sending invoices, paying bills and filing 1099s are often outside the base price. Intuit, for example, lists invoicing, bill pay, payroll and filing 1099s as not included in its bookkeeping service.</li></ul>"),
  ("What does it cost to hire a bookkeeper as an employee?",
   "<p>The Bureau of Labor Statistics reports a median annual wage of $50,670 for bookkeeping, accounting and auditing clerks in May 2025. The lowest 10 percent earned less than $36,000 and the highest 10 percent earned more than $74,550. In professional, scientific and technical services, which includes agencies and consultancies, the median was $51,880.</p>"
   "<p>Those are wages only. An employee also costs payroll taxes, benefits and management time, and the BLS says most of these clerks work full time. For a business with 2 to 15 people, the bookkeeping is often a few days of work a month, which is why many hire an outside bookkeeper or service instead.</p>"),
  ("Do I still pay for software on top of the bookkeeper?",
   "<p>Usually yes. Most bookkeepers work in your QuickBooks Online or Xero file, and the subscription is billed to you. As of December 2026, Intuit lists QuickBooks Online at regular prices from $38 a month (Simple Start) to $340 a month (Advanced), and Xero lists its US plans from $27 to $97 a month.</p>"
   "<p>Ask whether a quote includes the software. If you're still deciding between software alone and paying for help, see <a href=\"/answers/bookkeeper-vs-software-vs-ai-bookkeeping/\">bookkeeper, software or AI bookkeeping</a>.</p>"),
  ("Example: a 6-person consulting firm comparing quotes",
   "<p>These are made-up numbers to show how to compare quotes, not a real client or real market prices.</p>"
   "<ul><li>The firm has 2 bank accounts and 1 credit card, with about 180 transactions a month, and the books are 3 months behind (made-up numbers).</li>"
   "<li>Quote A is hourly: about 6 hours a month at $60 an hour = $360 a month, with catch-up billed at the same rate, estimated at 20 hours = $1,200 (made-up numbers).</li>"
   "<li>Quote B is a flat $450 a month for up to 3 accounts, plus a one-time $900 cleanup (made-up numbers).</li>"
   "<li>Over 12 months, Quote A is about $5,520 and Quote B is $6,300, but Quote A rises if the hours run long (made-up numbers).</li></ul>"
   "<p>The cheaper quote on paper isn't always cheaper. Compare what each one includes: monthly reconciliation of every account, a close date, reports, and who reviews the work.</p>"),
 ],
 "help": "<p>If your books are behind, you can't tell whether last month was profitable, or bookkeeping keeps eating your evenings, paying for help usually costs less than your own time. As one example of flat monthly pricing, <a href=\"/monthly-bookkeeping/\">Computatio's Monthly Books</a> is $500 a month for up to 2 bank accounts and 2 credit cards, and a person reviews and signs off on every account.</p>",
 "service": "monthly",
 "faq": [
  ("Is it cheaper to pay a bookkeeper hourly or monthly?", "It depends on how steady the work is: hourly can cost less for light, irregular work, while a flat monthly fee gives you a fixed cost and no surprise bills."),
  ("How much does a full-time bookkeeper earn?", "The Bureau of Labor Statistics reports a median of $50,670 a year, or $24.36 an hour, for bookkeeping, accounting and auditing clerks in May 2025."),
  ("Does catching up on old months cost extra?", "Usually yes. Months that were never reconciled are commonly quoted as a separate one-time cleanup before monthly work starts."),
  ("Is the software included in a bookkeeper's price?", "Often not. Ask, because QuickBooks Online and Xero subscriptions are usually billed to the business."),
 ],
 "sources": [
  ("U.S. Bureau of Labor Statistics: Bookkeeping, Accounting, and Auditing Clerks", "https://www.bls.gov/ooh/office-and-administrative-support/bookkeeping-accounting-and-auditing-clerks.htm"),
  ("Intuit: Learn about the Intuit Experts bookkeeping service", "https://quickbooks.intuit.com/learn-support/en-us/help-article/new-subscriptions/learn-quickbooks-live-bookkeeping-service/L5lZiwlRS_US_en_US"),
  ("Intuit: QuickBooks Online pricing", "https://quickbooks.intuit.com/pricing/"),
  ("Xero: US pricing plans", "https://www.xero.com/us/pricing-plans/"),
 ],
},
{
 "slug": "what-should-monthly-bookkeeping-include",
 "published": "2026-12-17", "updated": "2026-12-17",
 "question": "What should a monthly bookkeeping service include?",
 "title": "What Monthly Bookkeeping Should Include | Computatio",
 "desc": "Every transaction categorized, every account reconciled to its statement each month, a set close date, a profit and loss report and balance sheet, and a review.",
 "answer": "A monthly bookkeeping service should, at a minimum, categorize every transaction and reconcile every bank and credit card account to its statement once a month, by a set date. It should also send you a profit and loss report and a balance sheet each month and tell you who reviewed the work; cleanup of past months, payroll, bill pay and tax returns are usually extra, so check the scope in writing.",
 "sections": [
  ("What should I get every month?",
   "<p>The core of monthly bookkeeping is the same everywhere: sort every transaction and prove the books match the bank. Intuit describes its own monthly service the same way: each month, the bookkeeper categorizes your transactions and reconciles your accounts. Anything less than that isn't really bookkeeping.</p>"
   "<table><thead><tr><th>Deliverable</th><th>What it means</th><th>How to check it</th></tr></thead><tbody>"
   "<tr><td>Categorization</td><td>Every transaction has an income or expense category</td><td>Nothing left in uncategorized or a catch-all account</td></tr>"
   "<tr><td>Reconciliation</td><td>Every bank, credit card and loan account matches its statement</td><td>Ask for the reconciliation report; the difference should be $0.00</td></tr>"
   "<tr><td>Close date</td><td>The month is finished by an agreed day</td><td>A date in writing, such as the 15th of the next month</td></tr>"
   "<tr><td>Reports</td><td>Profit and loss report and balance sheet</td><td>Sent to you each month, not only on request</td></tr>"
   "<tr><td>Questions list</td><td>Transactions the bookkeeper couldn't identify</td><td>A short list you answer, instead of guesses</td></tr>"
   "<tr><td>Review</td><td>A person checks the work before it's final</td><td>You know who reviewed it</td></tr>"
   "</tbody></table>"),
  ("Why does the close date matter?",
   "<p>A close date turns bookkeeping from \"whenever\" into a routine. If the books for November are done by mid-December, you can make decisions on numbers that are a few weeks old, not a few months old.</p>"
   "<p>Ask whether the bookkeeper locks finished months. In QuickBooks Online, an admin can set a closing date and a password so earlier months can't be changed by accident. That matters most at year-end; see the <a href=\"/answers/year-end-bookkeeping-checklist/\">year-end bookkeeping checklist</a>.</p>"),
  ("Which reports should I expect, and should someone walk me through them?",
   "<p>The two reports to expect every month are the profit and loss report, which shows whether you made money, and the balance sheet, which shows what you own and owe. The IRS says good records help you monitor the progress of your business and prepare your financial statements, and these two reports are where that happens.</p>"
   "<p>A short review call, monthly or quarterly, is worth asking about. Intuit says its bookkeepers are available to meet with you to go over updated reports. The point is that someone can explain a change you don't understand, not that you sit through a long meeting.</p>"),
  ("What is usually not included?",
   "<p>Many services keep the base price low by leaving out work that isn't bookkeeping. Read the scope before you sign, because these are the items that cause surprise bills.</p>"
   "<ul><li><strong>Cleanup of past months:</strong> usually a separate one-time project. Intuit's cleanup takes about 30 days from the time it gets everything it needs from you. See <a href=\"/answers/how-to-catch-up-on-bookkeeping/\">how to catch up on months of bookkeeping</a>.</li>"
   "<li><strong>Payroll:</strong> often a separate service or software add-on.</li>"
   "<li><strong>Sending invoices and paying bills:</strong> Intuit lists both as not included in its bookkeeping service.</li>"
   "<li><strong>Tax returns, sales tax filings and 1099s:</strong> Intuit also lists filing income or sales tax returns and creating 1099s as not included.</li>"
   "<li><strong>Financial or tax advice:</strong> specific questions about your situation are worth taking to a tax professional.</li></ul>"),
  ("Example: a 5-person design studio checking a proposal",
   "<p>These are made-up numbers to show what to look for, not a real client.</p>"
   "<ul><li>The studio has 2 bank accounts and 2 credit cards, about 140 transactions a month, and books 2 months behind (made-up numbers).</li>"
   "<li>Proposal A says \"monthly bookkeeping\" for $400 a month with no close date, no mention of reconciliation, and reports \"on request\" (made-up numbers).</li>"
   "<li>Proposal B lists categorization, reconciliation of all 4 accounts, a close by the 15th, a monthly profit and loss report and balance sheet, and a $700 cleanup for the 2 behind months (made-up numbers).</li></ul>"
   "<p>Proposal A looks cheaper, but it doesn't promise the work that keeps books accurate. Before signing, the owner asks Proposal A's provider to put reconciliation and a close date in writing and compares again. For how pricing usually works, see <a href=\"/answers/how-much-does-a-bookkeeper-cost/\">how much a bookkeeper costs</a>.</p>"),
  ("What are the red flags?",
   "<p>Be careful with any service that won't say what it does each month. These signs usually mean the books won't hold up at tax time.</p>"
   "<ul><li>No reconciliation, or \"the software does it automatically\" with no one checking.</li>"
   "<li>No close date, so the books are always \"almost done.\"</li>"
   "<li>Reports only when you ask, or none at all.</li>"
   "<li>Unidentified transactions quietly put in a catch-all category instead of asked about.</li>"
   "<li>No clear answer about who reviews the work.</li></ul>"),
 ],
 "help": "<p>If you're comparing services, look for the deliverables above in writing. <a href=\"/monthly-bookkeeping/\">Computatio's Monthly Books</a> categorizes and reconciles every account each month for $500 a month (up to 2 bank accounts and 2 credit cards), and a person reviews and signs off on every account.</p>",
 "service": "monthly",
 "faq": [
  ("Does monthly bookkeeping include tax filing?", "Usually not. Tax returns, sales tax filings and 1099s are commonly separate services; Intuit, for example, lists them as not included in its bookkeeping service."),
  ("Should a bookkeeper reconcile my credit cards too?", "Yes. Every bank, credit card and loan account should be reconciled to its statement each month, or errors can hide in the accounts that aren't checked."),
  ("How soon after month-end should my books be done?", "No official rule sets a date. What matters is that the service commits to a specific close date in writing and meets it."),
  ("Is catching up on old months part of monthly bookkeeping?", "Usually not. Months that were never done are normally quoted as a one-time cleanup before monthly work starts."),
 ],
 "sources": [
  ("Intuit: Learn about the Intuit Experts bookkeeping service", "https://quickbooks.intuit.com/learn-support/en-us/help-article/new-subscriptions/learn-quickbooks-live-bookkeeping-service/L5lZiwlRS_US_en_US"),
  ("Intuit: Edit your closed books in QuickBooks", "https://quickbooks.intuit.com/learn-support/en-us/help-article/customer-company-settings/edit-closed-books/L76xHuaZ5_US_en_US"),
  ("IRS: Why should I keep records?", "https://www.irs.gov/businesses/small-businesses-self-employed/why-should-i-keep-records"),
 ],
},
{
 "slug": "questions-to-ask-before-hiring-a-bookkeeper",
 "published": "2026-12-22", "updated": "2026-12-22",
 "question": "What should I ask before hiring a bookkeeper?",
 "title": "Questions to Ask Before Hiring a Bookkeeper | Computatio",
 "desc": "Ask which software they use, when each month closes, who reviews the work, how they access your accounts, what the price covers and what it leaves out.",
 "answer": "Before hiring a bookkeeper, ask 10 questions that cover the software they work in, the date each month's books will be finished, who reviews the work, how they will get into your accounts, and exactly what the price includes and excludes. Get the answers in writing, because a clear scope and a named reviewer matter more than the lowest monthly fee.",
 "sections": [
  ("What are the 10 questions to ask?",
   "<p>Use these in a first call or send them by email before you sign anything. A good bookkeeper answers each one plainly; vague answers are useful information too.</p>"
   "<table><thead><tr><th>#</th><th>Question</th><th>A good answer sounds like</th></tr></thead><tbody>"
   "<tr><td>1</td><td>Which software do you work in?</td><td>Names it, such as QuickBooks Online or Xero, and works in your file</td></tr>"
   "<tr><td>2</td><td>What do you do every month?</td><td>Categorize every transaction and reconcile every account to its statement</td></tr>"
   "<tr><td>3</td><td>When will each month be finished?</td><td>A specific close date, in writing</td></tr>"
   "<tr><td>4</td><td>Who reviews the work?</td><td>A named person checks it before it's final</td></tr>"
   "<tr><td>5</td><td>Which reports will I get?</td><td>A profit and loss report and balance sheet every month</td></tr>"
   "<tr><td>6</td><td>How will you access my accounts?</td><td>Their own login or accountant invite, never your password</td></tr>"
   "<tr><td>7</td><td>What does the price include?</td><td>A list of accounts, volume and deliverables covered</td></tr>"
   "<tr><td>8</td><td>What costs extra?</td><td>Cleanup, payroll, bill pay or tax filings named up front</td></tr>"
   "<tr><td>9</td><td>How do you handle transactions you can't identify?</td><td>A short questions list for you, not guesses</td></tr>"
   "<tr><td>10</td><td>How and how often will we talk?</td><td>A clear channel, a response time and a regular check-in</td></tr>"
   "</tbody></table>"),
  ("How should a bookkeeper get into my accounts?",
   "<p>A bookkeeper should never need your own username and password. In QuickBooks Online, you invite them from Settings, Manage users, then the Accountants tab. Intuit says accountant users get tools to review your books and make corrections, and inviting an accountant this way doesn't count toward your subscription's user limit.</p>"
   "<p>The Federal Trade Commission recommends the principle of least privilege: each person should have access only to what they need for their job. It also suggests multi-factor authentication, and before you outsource, it says to look into the company's data security practices and put your security expectations in writing.</p>"),
  ("Why does it matter who reviews the work?",
   "<p>Software and staff both make mistakes, so a second look is what catches them. Ask who checks each month before it's marked finished, and what they check.</p>"
   "<p>The stakes are yours. The IRS says taxpayers are ultimately responsible for all the information on their federal income tax return, no matter who prepares it, and your return is built from your books. The IRS also advises asking a preparer about fees and understanding their credentials before you hire them, and the same habits apply to a bookkeeper.</p>"),
  ("How do I compare price and scope?",
   "<p>Compare what you get, not just the monthly number. Two quotes at different prices often cover different work: one may reconcile every account each month, while another only categorizes transactions.</p>"
   "<p>Line the quotes up against the same list of deliverables. See <a href=\"/answers/what-should-monthly-bookkeeping-include/\">what monthly bookkeeping should include</a> for that list and <a href=\"/answers/how-much-does-a-bookkeeper-cost/\">how much a bookkeeper costs</a> for how pricing usually works.</p>"),
  ("Example: an 8-person architecture firm interviewing two bookkeepers",
   "<p>These are made-up numbers to show how the questions help, not a real client.</p>"
   "<ul><li>The firm has 2 bank accounts and 2 credit cards, and about 200 transactions a month (made-up numbers).</li>"
   "<li>Bookkeeper A quotes $350 a month, asks for the owner's QuickBooks Online login, and says the books will be \"done as soon as possible\" (made-up numbers).</li>"
   "<li>Bookkeeper B quotes $550 a month, asks to be invited as an accountant user, commits to closing each month by the 15th, and names who reviews the work (made-up numbers).</li>"
   "<li>Asked question 8, Bookkeeper A says reconciliation is $15 per account per month extra, or $60 for 4 accounts, bringing the real price to $410 (made-up numbers).</li></ul>"
   "<p>The gap is smaller than it first looked, and only Bookkeeper B answered the access, close date and review questions clearly. That is the kind of difference the 10 questions are meant to show.</p>"),
 ],
 "help": "<p>If you're hiring help because the books are behind or you can't tell whether you're profitable, ask these questions of anyone you talk to, including us. <a href=\"/monthly-bookkeeping/\">Computatio's Monthly Books</a> is $500 a month for up to 2 bank accounts and 2 credit cards, works in your QuickBooks Online or Xero file, and a person reviews and signs off on every account.</p>",
 "service": "monthly",
 "faq": [
  ("Should I give my bookkeeper my QuickBooks password?", "No. Invite them as an accountant user so they have their own login, which you can remove when the work ends."),
  ("Should I ask for a written agreement?", "Yes. Put the monthly deliverables, close date, price, exclusions and security expectations in writing, as the FTC suggests for any service provider handling your data."),
  ("Is the cheapest bookkeeper the best value?", "Not always. Compare quotes on the same list of deliverables, because a lower price often covers less work."),
 ],
 "sources": [
  ("Intuit: Invite accountant users", "https://quickbooks.intuit.com/learn-support/en-us/help-article/account-management/managing-accountant-users-quickbooks-online/L2AcdYvHw_US_en_US"),
  ("Federal Trade Commission: Protecting Personal Information, A Guide for Business", "https://www.ftc.gov/business-guidance/resources/protecting-personal-information-guide-business"),
  ("IRS: Tips for choosing a tax professional", "https://www.irs.gov/newsroom/tips-for-choosing-a-tax-professional"),
 ],
},
{
 "slug": "is-ai-bookkeeping-safe-and-accurate",
 "published": "2026-12-24", "updated": "2026-12-24",
 "question": "Is AI bookkeeping safe and accurate?",
 "title": "Is AI Bookkeeping Safe and Accurate? | Computatio",
 "desc": "AI is reliable at suggesting categories and matches for repeat transactions, but a person must review, reconcile and catch errors. Ask about data security.",
 "answer": "AI bookkeeping is generally accurate at suggesting categories and matches for routine, repeat transactions, but it still needs a person to review its suggestions, reconcile every account to its statement each month and fix what it gets wrong. It can be safe if the tool or service limits who can see your data, uses multi-factor sign-in and puts its security practices in writing, and either way the IRS holds you responsible for what ends up on your tax return.",
 "sections": [
  ("Where is AI reliable, and where does it fall short?",
   "<p>AI is good at patterns. If the same vendor shows up every month with the same kind of charge, the software learns it quickly. It is weaker with anything new, unusual or that needs context only you have.</p>"
   "<table><thead><tr><th>Task</th><th>How AI does</th><th>What a person still does</th></tr></thead><tbody>"
   "<tr><td>Repeat transactions (software, rent, payroll provider)</td><td>Usually reliable once it has history</td><td>Spot-checks and confirms</td></tr>"
   "<tr><td>Matching deposits to invoices</td><td>Good when amounts and names line up</td><td>Fixes partial payments and odd amounts</td></tr>"
   "<tr><td>New vendors and one-off purchases</td><td>Often guesses or offers no suggestion</td><td>Chooses the right category</td></tr>"
   "<tr><td>Business vs. personal spending</td><td>Can't know your intent</td><td>Moves personal items to owner draws</td></tr>"
   "<tr><td>Reconciliation to statements</td><td>Can suggest matches</td><td>Confirms the books match each statement to $0.00</td></tr>"
   "<tr><td>Judgment calls (equipment, loans, splits)</td><td>Not reliable on its own</td><td>Decides, or asks a tax professional</td></tr>"
   "</tbody></table>"),
  ("How does AI categorizing actually work in QuickBooks Online?",
   "<p>Intuit says QuickBooks Online suggests a match or category for each bank transaction based on your history and the transaction details. Suggestions carry confidence signals, and you review a suggestion and select Post before it goes into your books. If there isn't enough information, no suggestion appears.</p>"
   "<p>Intuit also says you can change a category if it's wrong and QuickBooks will learn for next time. That means early months need the most checking, and a wrong suggestion you accept can repeat. Xero lists automatic bank reconciliation on its Growing and Established plans, and as an add-on on Early. In both tools, the AI proposes and a person decides.</p>"),
  ("Is my financial data safe with an AI bookkeeping tool or service?",
   "<p>Safety depends more on how access is handled than on the AI itself. The Federal Trade Commission recommends the principle of least privilege, giving each person access only to what their job needs, and suggests multi-factor authentication. Before you outsource, the FTC says to check the provider's data security practices, put your expectations in a written contract and verify them.</p>"
   "<ul><li>Who at the company, and which tools, can see my bank and accounting data?</li>"
   "<li>Do you use your own login, or ask for mine? (The answer should be your own.)</li>"
   "<li>Is multi-factor sign-in required?</li>"
   "<li>Will you tell me about a security incident, and is that in the contract?</li></ul>"
   "<p>For a fuller list, see <a href=\"/answers/questions-to-ask-before-hiring-a-bookkeeper/\">what to ask before hiring a bookkeeper</a>.</p>"),
  ("Who is responsible if the AI gets it wrong?",
   "<p>You are. The IRS says taxpayers are ultimately responsible for all the information on their federal income tax return, regardless of who prepares it. Your return is built from your books, so a miscategorized expense becomes a wrong number on the return, whether a person or software made the mistake.</p>"
   "<p>That is why the review step matters. Reconciling each account every month catches duplicates and missing transactions that a categorizing tool won't flag. If your books don't reconcile, see <a href=\"/answers/bank-balance-doesnt-match-quickbooks/\">why your bank balance doesn't match QuickBooks</a>.</p>"),
  ("Example: a 3-person web studio turning on AI categorization",
   "<p>These are made-up numbers to show what review catches, not a real client or a measured accuracy rate.</p>"
   "<ul><li>The studio has about 110 transactions a month across 1 bank account and 1 credit card (made-up numbers).</li>"
   "<li>In month one, the software suggests categories for 90 of them; the owner corrects 12, including a $1,400 laptop suggested as office supplies and a $65 family dinner suggested as client meals (made-up numbers).</li>"
   "<li>By month three, corrections drop to 4 a month, mostly new vendors (made-up numbers).</li>"
   "<li>The card reconciliation is still off by $230 in month three: a refund the bank feed imported twice, which categorizing didn't catch (made-up numbers).</li></ul>"
   "<p>The AI saved real time, but the two errors that mattered most, the personal dinner and the duplicate refund, were caught by a person reviewing and reconciling. For the full comparison of options, see <a href=\"/answers/bookkeeper-vs-software-vs-ai-bookkeeping/\">bookkeeper, software or AI bookkeeping</a>.</p>"),
 ],
 "help": "<p>If you've turned on AI categorizing but nobody reviews the suggestions or reconciles the accounts each month, the speed isn't buying you accurate books. <a href=\"/monthly-bookkeeping/\">Computatio's Monthly Books</a> uses AI to do the sorting, and a person reviews and signs off on every account, for $500 a month (up to 2 bank accounts and 2 credit cards).</p>",
 "service": "monthly",
 "faq": [
  ("Can AI do my bookkeeping without any human review?", "Not reliably. Intuit's own process has you review and post each suggestion, and reconciling each account to its statement still needs a person."),
  ("Does AI get better over time?", "Intuit says QuickBooks Online learns when you change a category, so suggestions usually improve as it builds history with your transactions."),
  ("Should I give an AI tool my bank password?", "Connect banks through the accounting software's own bank connection, and don't share your personal login with any person or service."),
  ("Is AI bookkeeping accurate enough for my taxes?", "Only after review. The IRS holds you responsible for your return, so the books it's built from should be reviewed and reconciled first."),
 ],
 "sources": [
  ("Intuit: How AI suggestions help match and categorize bank transactions", "https://quickbooks.intuit.com/learn-support/en-us/help-article/bank-transactions/ai-suggestions-help-match-categorize-bank/L8FHOh4AD_US_en_US"),
  ("Xero: US pricing plans", "https://www.xero.com/us/pricing-plans/"),
  ("Federal Trade Commission: Protecting Personal Information, A Guide for Business", "https://www.ftc.gov/business-guidance/resources/protecting-personal-information-guide-business"),
  ("IRS: Tips for choosing a tax professional", "https://www.irs.gov/newsroom/tips-for-choosing-a-tax-professional"),
 ],
},
]
