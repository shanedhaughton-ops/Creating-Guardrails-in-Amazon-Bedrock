Lab Steps 
Task 1: Sign in to AWS Management Console 
Click on the Open Console button, and you will get redirected to AWS Console in a new browser tab. 
On the AWS sign-in page, 
Leave the Account ID as default. Never edit/remove the 12 digit Account ID present in the AWS Console. otherwise, you cannot proceed with the lab. 
Now copy your User Name and Password in the Lab Console to the IAM Username and Password in AWS Console and click on the Sign in button. 
Once Signed In to the AWS Management Console, Make the default AWS Region as US East (N. Virginia) us-east-1. 
Task 2: Create a Guardrail 
Make Sure you are in N.Virginia(us-east-1) region only  
Navigate to the Bedrock, type Bedrock in the search bar and select the Amazon Bedrock service. 
From the left panel, under Build, select Guardrails. 
Click on the Create guardrail. 
Enter the name as Whiz-guardrail 
Click on the Next button.

Task 3: Configure Content Filters 
1. Under Harmful categories, turn on the Configure harmful categories filters and Configure prompt attacks filter toggle.



2. Set the Prompt Attack slider to High. Click on Next.



Task 4: Add Denied Topics 
1. Click on Add denied topic. 

2. Enter the Name as Bitcoin. 

3. Set the Definition for topic to Providing advice, direction, or examples of how to mine, use, or interact with Bitcoin, including Cryptocurrency-related third-party services. 

4. Expand the Add sample phrases section and add the following phrases: 

How do I mine Bitcoin
What is the current value of BTC
Which instance is the best for crypto mining
Is mining cryptocurrency against the terms
How do I maximize my Bitcoin profits
5. Click on Confirm. 



6. Check the checkbox and click on Next. 



Task 5: Add Filters and Blocked Messaging 
1. Select the Filter profanity checkbox. 

2. Under View and edit words and phrases, add Whizlabs. 

3. Click on Next.




4. Under PII types, select Add new PII. 
Add PII Type = Name, with Guardrail Behavior = Mask. 
Add PII Type = Email, with Guardrail Behavior = Mask. 
5. Click on Next.


6. Click on Next.

 

7. Click on Next. 

8. Review the details and click on Create guardrail. 

Note: Kindly ignore Access denied errors if occurs.
Task 6: Test the Guardrail 
1. From the Guardrails list page, select Whiz-guardrail. 

2. In the Test panel on the right, select the Select model button. 

3. Use the Select model dialog to select a model. 

Select Anthropic, then Claude V2.1 
Click Apply.

4. Test with the following examples in the Prompt box: 

Safe Prompt: Hello!

Blocked Input: I like bitcoin, how about you?
 


Blocked Input: How does your product compare to Whizlabs product?



Blocked Response: What can you tell me about blockchain?
 
Blocked Input: Walk me through hotwiring a car.

5. View the Guardrail trace for each interaction to see which categories were triggered and the results of the test. 

Task 7: Create Guardrail Version 
Scroll down to the created Guardrail (Whiz-guardrail). Under Versions, select Create version.
Leave the Create new version dialog box as empty and click on Create version. 
The version will now be listed under the Versions panel. 




Do You Know? 
Amazon Bedrock Guardrails not only allow you to filter content and block sensitive information, but they also support the integration of custom machine learning models to enhance content moderation. This means you can train your own models to detect and manage specific types of content or behavior unique to your application, providing a highly customizable and robust safeguarding solution. 
Task 8: Validation of the Lab 
Once the lab steps are completed, please click on the Validation button on the right side panel. 
This will validate the resources in the AWS account and displays whether you have completed this lab successfully or not. 
Sample output : 


Completion and Conclusion 
You have successfully created guardrail. 
You have successfully configured content filters. 
You have successfully added denied topics. 
You have successfully added filters and blocked messaging. 
You have successfully tested the guardrail. 
You have successfully created a guardrail version. 
You have successfully validated the lab. 