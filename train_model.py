"""
Diet Recommendation ML Model Training Script
Trains a collaborative filtering model to improve food recommendations
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import pickle
import os

class DietRecommendationModel:
    """Machine Learning model for diet recommendations"""
    
    def __init__(self):
        self.kmeans_model = None
        self.scaler = None
        self.food_clusters = None
        self.is_trained = False
    
    def prepare_training_data(self, food_database):
        """
        Prepare training data from food database
        
        Args:
            food_database: Dictionary of foods with nutritional information
            
        Returns:
            DataFrame with features for clustering
        """
        data = []
        food_names = []
        
        for food_name, nutrients in food_database.items():
            food_names.append(food_name)
            data.append([
                nutrients['calories'],
                nutrients['protein'],
                nutrients['carbs'],
                nutrients['fat'],
                nutrients['fiber'],
                nutrients['sodium'],
                nutrients['sugar']
            ])
        
        df = pd.DataFrame(data, columns=[
            'Calories', 'Protein', 'Carbs', 'Fat', 'Fiber', 'Sodium', 'Sugar'
        ])
        df['Food'] = food_names
        
        return df
    
    def train(self, food_database, n_clusters=5):
        """
        Train the recommendation model
        
        Args:
            food_database: Dictionary of foods
            n_clusters: Number of clusters for K-means
        """
        print("Training Diet Recommendation Model...")
        
        # Prepare data
        df = self.prepare_training_data(food_database)
        
        # Extract features
        X = df[['Calories', 'Protein', 'Carbs', 'Fat', 'Fiber', 'Sodium', 'Sugar']].values
        
        # Normalize features
        self.scaler = StandardScaler()
        X_scaled = self.scaler.fit_transform(X)
        
        # Train K-means clustering
        self.kmeans_model = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        clusters = self.kmeans_model.fit_predict(X_scaled)
        
        df['Cluster'] = clusters
        self.food_clusters = df
        self.is_trained = True
        
        print(f"✅ Model trained successfully!")
        print(f"   - Foods clustered into {n_clusters} groups")
        print(f"   - Total foods: {len(food_database)}")
        print("\nFood Clusters:")
        for cluster in range(n_clusters):
            cluster_foods = df[df['Cluster'] == cluster]['Food'].tolist()
            print(f"   Cluster {cluster}: {', '.join(cluster_foods[:5])}{'...' if len(cluster_foods) > 5 else ''}")
        
        return self
    
    def recommend_similar_foods(self, food_name, n_recommendations=3):
        """
        Recommend similar foods based on clustering
        
        Args:
            food_name: Name of reference food
            n_recommendations: Number of similar foods to return
            
        Returns:
            List of recommended foods
        """
        if not self.is_trained:
            return []
        
        if food_name not in self.food_clusters['Food'].values:
            return []
        
        # Get cluster of the food
        food_cluster = self.food_clusters[self.food_clusters['Food'] == food_name]['Cluster'].values[0]
        
        # Get other foods in same cluster
        similar_foods = self.food_clusters[
            (self.food_clusters['Cluster'] == food_cluster) & 
            (self.food_clusters['Food'] != food_name)
        ]['Food'].tolist()
        
        return similar_foods[:n_recommendations]
    
    def get_food_cluster_info(self, cluster_id):
        """Get information about a specific food cluster"""
        if not self.is_trained:
            return None
        
        cluster_foods = self.food_clusters[self.food_clusters['Cluster'] == cluster_id]
        
        return {
            'cluster_id': cluster_id,
            'foods': cluster_foods['Food'].tolist(),
            'avg_calories': cluster_foods['Calories'].mean(),
            'avg_protein': cluster_foods['Protein'].mean(),
            'avg_carbs': cluster_foods['Carbs'].mean(),
            'avg_fat': cluster_foods['Fat'].mean(),
        }
    
    def save_model(self, filepath='models/diet_model.pkl'):
        """Save trained model to disk"""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'wb') as f:
            pickle.dump({
                'kmeans': self.kmeans_model,
                'scaler': self.scaler,
                'food_clusters': self.food_clusters
            }, f)
        print(f"✅ Model saved to {filepath}")
    
    def load_model(self, filepath='models/diet_model.pkl'):
        """Load trained model from disk"""
        if os.path.exists(filepath):
            with open(filepath, 'rb') as f:
                data = pickle.load(f)
                self.kmeans_model = data['kmeans']
                self.scaler = data['scaler']
                self.food_clusters = data['food_clusters']
                self.is_trained = True
            print(f"✅ Model loaded from {filepath}")
        else:
            print(f"⚠️ Model file not found at {filepath}")
    
    def get_model_stats(self):
        """Get statistics about the trained model"""
        if not self.is_trained:
            return None
        
        return {
            'total_foods': len(self.food_clusters),
            'n_clusters': len(self.food_clusters['Cluster'].unique()),
            'avg_calories_per_cluster': self.food_clusters.groupby('Cluster')['Calories'].mean().to_dict(),
            'food_count_per_cluster': self.food_clusters.groupby('Cluster').size().to_dict()
        }


def train_recommendation_model():
    """Main function to train the diet recommendation model"""
    
    # Import the food database from app.py
    import sys
    sys.path.insert(0, os.path.dirname(__file__))
    
    from app import FOOD_DATABASE
    
    # Create and train model
    model = DietRecommendationModel()
    model.train(FOOD_DATABASE, n_clusters=5)
    
    # Display statistics
    print("\n" + "="*50)
    print("MODEL STATISTICS")
    print("="*50)
    stats = model.get_model_stats()
    for key, value in stats.items():
        print(f"{key}: {value}")
    
    # Save model
    model.save_model()
    
    # Example recommendations
    print("\n" + "="*50)
    print("EXAMPLE RECOMMENDATIONS")
    print("="*50)
    test_foods = ['chicken breast', 'salmon', 'spinach', 'brown rice']
    for food in test_foods:
        if food in FOOD_DATABASE:
            similar = model.recommend_similar_foods(food, n_recommendations=2)
            if similar:
                print(f"{food.title()} → Similar foods: {', '.join([f.title() for f in similar])}")
    
    return model


if __name__ == "__main__":
    print("🎯 Diet Recommendation ML Model Training")
    print("="*50)
    model = train_recommendation_model()
