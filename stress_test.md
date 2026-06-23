# Label Stress Test

These examples are AI-generated r/csMajors-style posts used to test the label definitions before collecting the real dataset. They are not included in the training dataset.

## Borderline Example 1

Text:
"I applied to 250 internships and got nothing. CS is actually impossible now unless you go to a top 10 school."

Possible labels:
- personal_experience
- unsupported_take
- emotional_reaction

Final label:
unsupported_take

Reason:
The post includes personal experience, but the main point is a broad claim about the entire CS job market and school prestige without enough evidence.

## Borderline Example 2

Text:
"I was getting no interviews until I rewrote my resume bullets to include metrics, projects, and impact. After that I got two callbacks."

Possible labels:
- personal_experience
- actionable_advice

Final label:
personal_experience

Reason:
The post indirectly gives useful information, but it mainly describes what happened to the writer. If it gave direct steps for rewriting resume bullets, it would be actionable_advice.

## Borderline Example 3

Text:
"Stop wasting time on side projects. Just do LeetCode."

Possible labels:
- actionable_advice
- unsupported_take

Final label:
unsupported_take

Reason:
The post sounds like advice, but it is too broad and unsupported. It does not explain when, why, or how the recommendation should be followed.

## Borderline Example 4

Text:
"For behavioral interviews, write down 5 stories ahead of time: conflict, leadership, failure, teamwork, and debugging. Practice each with the STAR format."

Possible labels:
- actionable_advice
- personal_experience

Final label:
actionable_advice

Reason:
The post gives concrete steps another student can realistically follow.

## Borderline Example 5

Text:
"I bombed my Google phone screen today. I knew the pattern but froze when the interviewer asked follow-up questions."

Possible labels:
- personal_experience
- emotional_reaction

Final label:
personal_experience

Reason:
The post describes a specific event and what happened. If the post mainly said "I feel terrible and I am not good enough," it would be emotional_reaction.

## Borderline Example 6

Text:
"I cannot do this anymore. Every application feels pointless."

Possible labels:
- personal_experience
- emotional_reaction

Final label:
emotional_reaction

Reason:
The post mainly expresses discouragement and stress without giving a detailed story, argument, or advice.

## Result of Stress Test

The label definitions handled these borderline examples well enough to continue. The most difficult boundary is between personal_experience and unsupported_take when a writer uses their own recruiting outcome to make a broad claim about the entire CS job market. The decision rule is to label it unsupported_take if the broad claim is the main point.
