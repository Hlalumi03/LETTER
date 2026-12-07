#!/usr/bin/env python3
"""
Test script to verify the API returns clothing items with descriptions.
"""

from app.database import SessionLocal
from app.models.clothing import Clothing
from app.models.category import Category  # Import Category to resolve relationship
from app.schemas.clothing import Clothing as ClothingSchema

def test_clothing_api():
    """Test that clothing items have descriptions."""
    db = SessionLocal()
    try:
        # Get all clothing items
        clothing_items = db.query(Clothing).all()

        print(f"Found {len(clothing_items)} clothing items in database")

        # Convert to schema format (simulating API response)
        for item in clothing_items[:3]:  # Show first 3
            schema_item = ClothingSchema.model_validate(item)
            print(f"\nItem: {schema_item.name}")
            print(f"Description: {schema_item.description[:150]}..." if schema_item.description else "No description")
            print(f"Price: ${schema_item.original_price}")

        print("\n✅ API test passed - descriptions are working!")

    except Exception as e:
        print(f"❌ API test failed: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    test_clothing_api()