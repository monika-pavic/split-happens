from __future__ import annotations

import logging
from decimal import Decimal, ROUND_HALF_UP
from typing import List
import heapq

logger = logging.getLogger(__name__)


class CalculationService:
    """
    Calculates minimal payments between group members based on balances.
    Uses a heap-based algorithm to minimize cash flow.
    Inspired by GeeksForGeeks cash flow minimization algorithm.
    """

    @staticmethod
    def _to_cents(amount: Decimal) -> int:
        """Convert Decimal to cents (int) with proper rounding."""
        return int((Decimal(amount) * Decimal("100")).quantize(Decimal("1"), rounding=ROUND_HALF_UP))

    @staticmethod
    def _from_cents(cents: int) -> Decimal:
        """Convert cents (int) back to Decimal with 2 decimal places."""
        return (Decimal(cents) / Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    @staticmethod
    def calculate_min_cash_flow(
        user_balances: dict[int, Decimal],
        subset_users: list[int] | None = None,
    ) -> List[dict]:
        """
        Calculates minimal payments between users to settle all debts.
        Uses a greedy heap-based algorithm to match debtors with creditors.
        
        Algorithm:
        1. Separate users into debtors (negative balance) and creditors (positive balance)
        2. Use min-heaps to efficiently match largest debtor with largest creditor
        3. Transfer the minimum amount needed to settle one party completely
        4. Repeat until all balances are settled
        
        Args:
            user_balances: Dictionary mapping user_id to balance as Decimal
            subset_users: Optional list of user_ids to include (default: all non-zero balances)
        
        Returns:
            List of payment dictionaries:
            [{"payer_id": int, "receiver_id": int, "amount": Decimal}, ...]
            
        Example:
            >>> balances = {1: Decimal("100.00"), 2: Decimal("-50.00"), 3: Decimal("-50.00")}
            >>> payments = CalculationService.calculate_min_cash_flow(balances)
            >>> # Returns: [{"payer_id": 2, "receiver_id": 1, "amount": Decimal("50.00")},
            >>>           {"payer_id": 3, "receiver_id": 1, "amount": Decimal("50.00")}]
        """
        if not user_balances:
            return []

        # Filter: only users in subset or all users with non-zero balance
        if subset_users:
            balances = {uid: user_balances[uid] for uid in subset_users if uid in user_balances}
        else:
            balances = {uid: amt for uid, amt in user_balances.items() if amt != Decimal("0.00")}

        if not balances:
            return []

        # Convert to cents for precision (avoid floating point errors)
        balances_cents = {uid: CalculationService._to_cents(amt) for uid, amt in balances.items()}

        # Separate debtors (negative balance) and creditors (positive balance)
        # Using heaps for efficient extraction of max/min values
        debtors = []  # Min heap: (debt_cents, user_id) - sorts by debt amount
        creditors = []  # Min heap: (credit_cents, user_id) - sorts by credit amount

        for user_id, net_cents in balances_cents.items():
            if net_cents < 0:
                # Negative balance: user owes money (is a debtor)
                heapq.heappush(debtors, (abs(net_cents), user_id))
            elif net_cents > 0:
                # Positive balance: user should receive money (is a creditor)
                heapq.heappush(creditors, (net_cents, user_id))

        payments = []

        # Main settlement loop: match debtors with creditors
        while debtors and creditors:
            # Extract debtor with highest debt and creditor with highest credit
            debt_cents, debtor_id = heapq.heappop(debtors)
            credit_cents, creditor_id = heapq.heappop(creditors)

            # Transfer the minimum of remaining debt and credit
            # This ensures at least one party is settled completely in this transaction
            transfer_cents = min(debt_cents, credit_cents)
            payment_amount = CalculationService._from_cents(transfer_cents)

            if payment_amount > Decimal("0.00"):
                payments.append({
                    "payer_id": debtor_id,
                    "receiver_id": creditor_id,
                    "amount": payment_amount,
                })

            # Calculate remaining balances after this transaction
            remaining_debt = debt_cents - transfer_cents
            remaining_credit = credit_cents - transfer_cents

            # Re-add parties with remaining balances back to heaps
            if remaining_debt > 0:
                heapq.heappush(debtors, (remaining_debt, debtor_id))
            if remaining_credit > 0:
                heapq.heappush(creditors, (remaining_credit, creditor_id))

        logger.info(f"Calculated {len(payments)} minimal cash flow payments")
        return payments

    @staticmethod
    def calculate_min_cash_flow_for_group(
        group_id: int,
        user_balances: dict[int, Decimal],
        subset_users: list[int] | None = None,
    ) -> List[dict]:
        """
        Wrapper for calculate_min_cash_flow that includes group_id in results.
        
        Args:
            group_id: ID of the group
            user_balances: Dictionary mapping user_id to balance as Decimal
            subset_users: Optional list of user_ids to include in settlement
        
        Returns:
            List of payment dictionaries with group_id included:
            [{"payer_id": int, "receiver_id": int, "amount": Decimal, "group_id": int}, ...]
        """
        payments = CalculationService.calculate_min_cash_flow(user_balances, subset_users)
        
        # Add group_id to each payment
        for payment in payments:
            payment["group_id"] = group_id
        
        logger.info(f"Calculated {len(payments)} payments for group {group_id}")
        return payments

    @staticmethod
    def verify_settlement(
        original_balances: dict[int, Decimal],
        payments: List[dict],
    ) -> bool:
        """
        Verifies that the calculated payments correctly settle all balances.
        
        Args:
            original_balances: Original user balances before settlement
            payments: List of calculated payments
        
        Returns:
            True if all balances are settled to 0, False otherwise
        """
        # Create a copy of original balances to simulate payments
        simulated_balances = {uid: Decimal(amt) for uid, amt in original_balances.items()}

        # Apply each payment to simulated balances
        for payment in payments:
            payer_id = payment["payer_id"]
            receiver_id = payment["receiver_id"]
            amount = Decimal(payment["amount"])

            simulated_balances[payer_id] = simulated_balances.get(payer_id, Decimal("0.00")) + amount
            simulated_balances[receiver_id] = simulated_balances.get(receiver_id, Decimal("0.00")) - amount

        # Check if all non-zero balances are settled
        for balance in simulated_balances.values():
            if balance != Decimal("0.00"):
                logger.warning(f"Settlement verification failed: remaining balance {balance}")
                return False

        logger.info("Settlement verification passed: all balances settled")
        return True

    @staticmethod
    def calculate_settlement_count(
        user_balances: dict[int, Decimal],
    ) -> int:
        """
        Calculates the number of minimal transactions needed to settle all debts.
        
        Args:
            user_balances: Dictionary mapping user_id to balance as Decimal
        
        Returns:
            Number of payments needed for complete settlement
        """
        payments = CalculationService.calculate_min_cash_flow(user_balances)
        return len(payments)
