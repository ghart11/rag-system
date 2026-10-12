# Evaluation Questions

Test questions with known answers, for checking the RAG system. "Source" names the document and section that holds the answer. Questions marked **(multi-doc)** need facts from more than one document.

## Single-document questions

1. **How many PTO days does an employee with 4 years of service get?**
   20 days per year. Source: HAL-HR-001 > Paid Time Off

2. **What is the daily meal allowance for international travel?**
   $110 per day. Source: HAL-HR-001 > Expenses and Travel

3. **What was Halcyon's total Q3 2026 revenue, and how did it compare with plan?**
   $48.6M, 5.1% below the $51.2M plan (up 11% year over year). Source: HAL-FIN-014 > Revenue by Channel

4. **What is the minimum monthly fee under the Pinecrest MSA?**
   $85,000. Source: HAL-LEG-007 > 4. Fees and Payment

5. **When is scheduled WMS maintenance excluded from downtime?**
   Sundays 1:00 to 5:00 a.m. Pacific Time, with at least 72 hours' notice. Source: HAL-LEG-007 > 5. Service Levels

6. **What is the Ridgeline 2's trail weight and MSRP?**
   3 lb 2 oz (1.42 kg); $429. Source: HAL-PRD-022 > Product Specifications

7. **Who manufactures the Ridgeline 2, and how big is the first production run?**
   Tanzo Outdoor Manufacturing (Binh Duong, Vietnam); 18,000 units. Source: HAL-PRD-022 > Manufacturing and Supply

8. **How long did the September 5 outage last?**
   6 hours 36 minutes (9:12 a.m. to 3:48 p.m. MT). Source: HAL-OPS-031 > Summary

## Multi-document questions

9. **(multi-doc) Was Pinecrest allowed to run the database migration on September 5?**
   No. September 5 falls within the Labor Day Peak Period (the seven days before and including Labor Day, September 7). Section 8 requires 14 days' notice and Halcyon's written approval for non-emergency changes, and Pinecrest gave no notice. Sources: HAL-OPS-031 > Root Cause; HAL-LEG-007 > 8. Peak Season Change Freeze

10. **(multi-doc) What WMS service credit does Pinecrest owe for September?**
    5%, because 99.08% availability falls in the 99.0% to below 99.9% band. Pinecrest also owes 3% more for missing the same-day shipping SLA, for 8% in total. Sources: HAL-OPS-031 > Contract and SLA Implications; HAL-LEG-007 > 6. Service Credits

11. **(multi-doc) Did Pinecrest meet its incident notification obligation?**
    No. Its first notice came 2 hours 40 minutes after the outage began, and a Severity 1 incident requires notice within 1 hour. Sources: HAL-OPS-031 > Timeline; HAL-LEG-007 > 7. Incident Notification

12. **(multi-doc) Can Halcyon terminate the Pinecrest contract today?**
    Not yet for SLA failures. September was the second SLA failure (after May), and termination for cause requires three within a rolling six months. However, the unannounced change during a Peak Period that caused a Severity 1 incident is a material breach under Section 8. Material breaches give Halcyon a termination right if they are not cured within 30 days of notice. Sources: HAL-FIN-014 > Fulfillment and Vendor Performance; HAL-LEG-007 > 8, 11

13. **(multi-doc) How did the outage affect Q3 gross margin?**
    Margin fell to 46.8% because of $310K in expedited freight, a 15% discount code that cost about $260K, and about $180K in tariffs. The first two came directly from the outage. Sources: HAL-FIN-014 > Margin and Profitability; HAL-OPS-031 > Customer and Business Impact

14. **(multi-doc) What risk does the Pinecrest relationship pose to the Ridgeline 2 launch, and what is being done about it?**
    The tent ships from the Reno warehouse during peak season. Mitigations: stagger preorder releases over 5 days, get written confirmation of the November 15 to December 31 change freeze, and evaluate a secondary 3PL (up to $450K requested from the board). Sources: HAL-PRD-022 > Launch Risks and Mitigations; HAL-OPS-031 > Action Items; HAL-FIN-014 > Decisions Requested from the Board

15. **(multi-doc) Can an employee accept a gift from Pinecrest while Halcyon evaluates a secondary 3PL?**
    Employees involved in vendor selection may not accept gifts of any value from vendors bidding for work. Other employees must disclose vendor gifts worth more than $100. Sources: HAL-HR-001 > Code of Conduct and Reporting Concerns; HAL-FIN-014 > Fulfillment and Vendor Performance
