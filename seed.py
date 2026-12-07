#!/usr/bin/env python3
"""
Seed script to populate the database with sample data.
Run this script to add categories and clothing items with descriptions.
"""

from app.database import SessionLocal, engine, Base
from app.models.category import Category
from app.models.clothing import Clothing
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def seed_database():
    """Seed the database with sample categories and clothing items."""
    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        # Check if data already exists
        existing_categories = db.query(Category).all()
        existing_category_names = {cat.name for cat in existing_categories}

        # Create categories that don't exist
        categories_to_add = []
        for cat_data in [
            ("Men's Wear", "/static/images/mens-wear.jpg"),
            ("Women's Wear", "/static/images/womens-wear.jpg"),
            ("Accessories", "/static/images/accessories.jpg"),
            ("Footwear", "/static/images/footwear.jpg"),
        ]:
            if cat_data[0] not in existing_category_names:
                categories_to_add.append(Category(name=cat_data[0], image_url=cat_data[1]))

        if categories_to_add:
            db.add_all(categories_to_add)
            db.commit()
            for category in categories_to_add:
                db.refresh(category)
            logger.info(f"Created {len(categories_to_add)} new categories")

        # Get all categories (existing + new)
        all_categories = db.query(Category).all()
        category_map = {cat.name: cat for cat in all_categories}

        # Create clothing items with descriptions
        clothing_items = [
            # Men's Wear
            Clothing(
                name="Classic White T-Shirt",
                type="T-Shirt",
                original_price=25.99,
                sale_price=19.99,
                image_url="/static/images/white-tshirt.jpg",
                category_id=category_map["Men's Wear"].id,
                description="A timeless classic white cotton t-shirt. Made from 100% organic cotton for comfort and durability. Perfect for casual wear or as a base layer. Features a crew neck and short sleeves."
            ),
            Clothing(
                name="Blue Denim Jeans",
                type="Jeans",
                original_price=79.99,
                sale_price=59.99,
                image_url="/static/images/blue-jeans.jpg",
                category_id=category_map["Men's Wear"].id,
                description="Premium blue denim jeans with a slim fit. Crafted from high-quality denim that gets better with age. Features five-pocket styling, button fly, and reinforced stitching for long-lasting wear."
            ),
            Clothing(
                name="Navy Blazer",
                type="Blazer",
                original_price=149.99,
                sale_price=119.99,
                image_url="/static/images/navy-blazer.jpg",
                category_id=category_map["Men's Wear"].id,
                description="Elegant navy wool blend blazer. Perfect for business casual or formal occasions. Features notch lapels, two-button closure, and functional pockets. Lined for comfort and structure."
            ),

            # Women's Wear
            Clothing(
                name="Floral Summer Dress",
                type="Dress",
                original_price=89.99,
                sale_price=69.99,
                image_url="/static/images/floral-dress.jpg",
                category_id=category_map["Women's Wear"].id,
                description="Beautiful floral print summer dress made from lightweight chiffon. Features a flattering A-line silhouette, adjustable straps, and a comfortable fit. Perfect for garden parties or casual outings."
            ),
            Clothing(
                name="Black Leather Jacket",
                type="Jacket",
                original_price=199.99,
                sale_price=159.99,
                image_url="/static/images/leather-jacket.jpg",
                category_id=category_map["Women's Wear"].id,
                description="Stylish black leather jacket with a modern fit. Made from genuine leather with a soft lambskin lining. Features asymmetric zip closure, multiple pockets, and adjustable cuffs. A wardrobe essential."
            ),
            Clothing(
                name="Cashmere Sweater",
                type="Sweater",
                original_price=129.99,
                sale_price=99.99,
                image_url="/static/images/cashmere-sweater.jpg",
                category_id=category_map["Women's Wear"].id,
                description="Luxurious cashmere sweater in a soft gray hue. Made from 100% cashmere for unparalleled softness and warmth. Features a crew neck, long sleeves, and ribbed cuffs and hem. Perfect for layering."
            ),

            # Accessories
            Clothing(
                name="Leather Belt",
                type="Belt",
                original_price=39.99,
                sale_price=29.99,
                image_url="/static/images/leather-belt.jpg",
                category_id=category_map["Accessories"].id,
                description="Classic brown leather belt with a polished brass buckle. Made from genuine leather that develops a beautiful patina over time. Features 1.5-inch width and five belt holes for adjustable fit."
            ),
            Clothing(
                name="Silk Scarf",
                type="Scarf",
                original_price=49.99,
                sale_price=39.99,
                image_url="/static/images/silk-scarf.jpg",
                category_id=category_map["Accessories"].id,
                description="Elegant silk scarf with a beautiful paisley pattern. Made from 100% silk for a luxurious feel. Measures 90cm x 90cm and can be styled in multiple ways. Perfect for adding a touch of sophistication."
            ),

            # Footwear
            Clothing(
                name="White Sneakers",
                type="Sneakers",
                original_price=89.99,
                sale_price=69.99,
                image_url="/static/images/white-sneakers.jpg",
                category_id=category_map["Footwear"].id,
                description="Classic white canvas sneakers with rubber soles. Features breathable canvas upper, cushioned insole, and durable rubber outsole. Perfect for casual wear and easy to style with any outfit."
            ),
            Clothing(
                name="Brown Leather Boots",
                type="Boots",
                original_price=159.99,
                sale_price=129.99,
                image_url="/static/images/leather-boots.jpg",
                category_id=category_map["Footwear"].id,
                description="Timeless brown leather ankle boots. Made from genuine leather with a Goodyear welt construction for durability. Features pull-on design, leather lining, and stacked heel. Versatile for casual or smart casual looks."
            ),
        ]

        db.add_all(clothing_items)
        db.commit()

        logger.info(f"Created {len(clothing_items)} clothing items with descriptions")

        logger.info("Database seeding completed successfully!")

    except Exception as e:
        logger.error(f"Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()