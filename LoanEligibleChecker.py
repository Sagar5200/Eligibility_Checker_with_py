print("--- Loan Eligibility Checker (Yes/No Input) ---")

# Outer loop controls the entire application session (for major restarts)
while True:
    print("\n----- New Application Start -----")

    # Inner loop handles the input and eligibility check
    while True:
        income = input("Enter Income: ").lower().strip()
        credit = input("Enter credit: ").lower().strip()

        high_income = income in ('yes', 'y', 'true', 't')
        good_credit = credit in ('yes', 'y', 'true', 't')

        if high_income and good_credit:
            # ✅ ELIGIBLE: Show success and break the inner loop
            message = "✅ Eligible"
            print(f"Congratulations!You are {message} for the loan")
            break

        else:
            # ❌ NOT ELIGIBLE: Provide feedback and ask for a restart/exit
            messagne = "❌ Not eligible"

            missing_requirements = []
            if not high_income:
                missing_requirements.append("High Income")
            if not good_credit:
                missing_requirements.append("Good Credit")

            print(
                f"{message}. Missing requirement(s): {', '.join(missing_requirements)}.")

            # --- NEW LOGIC: Restart prompt when NOT eligible ---
            restart_promt = input(
                "Do you want to check another application? (yes/no): ").lower().strip()

            if restart_promt in ('yes', 'true', 'y', 't'):
                # Continue the inner loop, asking for new income/credit inputs
                print("\nRestarting input.....")
                continue
            else:
                # User chose not to restart, break the INNER loop
                print("\nEnding session.")
                break  # Break out of the INNER loop

    # --- Session Exit Control ---
    # This point is reached when the user is Eligible OR when the user chooses 'No' to the restart_prompt.

    # Check if the user is ending the session or if they just passed eligibility and are done.
    if high_income and good_credit:
        final_prompt = input(
            "\nDo you want to check another applications? (yes/no)").lower().strip()
        if final_prompt not in ('yes', 'y', 'true', 't'):
            print("\nThank you for using the Eligibility Checker. Goodbye!")
            break  # Exit the OUTER loop
        else:
            continue  # Go back to the top of the OUTER loop
    else:
        # If the inner loop broke because the user said 'no' to the restart_prompt (when ineligible)
        print("\nThank you for using the Eligibility checker. Goodbye!")
        break  # Exit the OUTER loop
