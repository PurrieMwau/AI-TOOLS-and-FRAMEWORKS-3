PART ONE:
-------Q1-------
TensorFlow uses static computation graphs; PyTorch uses dynamic graphs. PyTorch is easier for research; TensorFlow is better for production and deployment.

PyTorch: Pythonic, intuitive, dynamic execution. Ideal for experimentation and academic research.

TensorFlow: Optimized for scalability, deployment (e.g., mobile, web), and production environments.

Choose PyTorch if you want flexibility and fast prototyping.

Choose TensorFlow if you need robust deployment tools and cross-platform support.

-------Q2-------
1. Prototyping and Experimentation: Jupyter Notebooks allow data scientists to quickly test models, tweak parameters, and visualize results interactively.

2. Documentation and Collaboration: They combine code, output, and markdown notes in one place, making it easy to share and explain AI workflows with teams.

-------Q3-------
spaCy enhances NLP tasks by providing advanced linguistic features like tokenization, part-of-speech tagging, and named entity recognition—far beyond basic string manipulation.

Here’s how spaCy improves NLP workflows:

Tokenization: spaCy breaks text into meaningful units (tokens), handling punctuation, contractions, and special characters more accurately than split() or regex.

Part-of-Speech Tagging: It identifies grammatical roles (noun, verb, etc.), enabling syntactic analysis.

Named Entity Recognition (NER): spaCy detects entities like names, dates, and locations, which basic string methods cannot do.

Dependency Parsing: It maps relationships between words, useful for understanding sentence structure.

Lemmatization: Converts words to their base form (e.g., “running” → “run”), aiding semantic analysis.

Speed and Accuracy: spaCy is optimized for performance with Cython, making it fast and production-ready.

In short, spaCy transforms raw text into structured data, enabling sophisticated NLP tasks that basic string operations can't handle.


COMPARATIVE ANALYSIS BETWEEN SCIKIT-LEARN AND TENSORFLOW
Scikit-learn is best for classical ML and easier for beginners; TensorFlow excels in deep learning and has broader community support.

.

🔍 Target Applications
Scikit-learn: Focuses on classical machine learning like regression, classification, clustering, and dimensionality reduction.

TensorFlow: Designed for deep learning and building complex neural networks, especially for large-scale production systems.

🧑‍🏫 Ease of Use for Beginners
Scikit-learn: Very beginner-friendly with a clean API and simple syntax. Ideal for quick prototyping and learning ML basics.

TensorFlow: Steeper learning curve due to its complexity and flexibility. TensorFlow 2.x improved usability with Keras integration, but still more advanced than Scikit-learn.

🌐 Community Support
Scikit-learn: Strong academic and research community. Extensive documentation and tutorials available.

TensorFlow: Massive global community backed by Google. Rich ecosystem with tools for deployment, mobile, and web integration.

-------ETHICAL CONSIDERATIONS-------
🔍 Potential Biases
MNIST Model:

Bias may arise from overfitting to certain digits or handwriting styles.

Lack of diversity in digit styles (e.g., cultural variations in writing “1” or “7”) can reduce fairness.

Amazon Reviews Model:

Sentiment analysis may misinterpret sarcasm, slang, or dialects.

NER might miss brand names or misclassify entities due to limited training data or domain-specific language.

🛠️ Mitigation Tools
TensorFlow Fairness Indicators:

Evaluate model performance across subgroups (e.g., age, region, writing style).

Identify disparities in accuracy or false positives/negatives.

spaCy Rule-Based Systems:

Customize entity recognition with patterns to improve brand/product detection.

Reduce bias by explicitly defining rules for underrepresented entities or linguistic styles.

