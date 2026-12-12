import unittest
from src.scanner import score_longtail_candidate


class TestLongTailScoring(unittest.TestCase):
    def test_safe_revoked_longtail_scores_high(self):
        coin = {"market_cap": 12_000_000, "total_volume": 3_000_000, "price_change_percentage_24h": 14.5}
        onchain = {"onchainVerified": True, "mintAuthority": None, "freezeAuthority": None}
        score, flags = score_longtail_candidate(coin, onchain)
        self.assertGreaterEqual(score, 90)
        self.assertIn("MINT_REVOKED", flags)
        self.assertIn("FREEZE_REVOKED", flags)

    def test_active_freeze_authority_penalized(self):
        coin = {"market_cap": 5_000_000, "total_volume": 300_000, "price_change_percentage_24h": 1.0}
        onchain = {"onchainVerified": True, "mintAuthority": "SomeAuth111", "freezeAuthority": "FreezeAuth111"}
        score, flags = score_longtail_candidate(coin, onchain)
        self.assertLessEqual(score, 40)
        self.assertIn("ACTIVE_FREEZE_AUTHORITY", flags)


if __name__ == "__main__":
    unittest.main()
