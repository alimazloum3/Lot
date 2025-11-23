#!/bin/bash
# Install pip without sudo

echo "Installing pip for current user..."

# Download get-pip.py
curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py

# Install pip for user
python3 get-pip.py --user

# Clean up
rm get-pip.py

# Add to PATH if needed
echo ""
echo "Pip installed successfully!"
echo ""
echo "You may need to add pip to your PATH. Run:"
echo "  export PATH=\"\$HOME/.local/bin:\$PATH\""
echo ""
echo "Then try:"
echo "  pip install -r requirements.txt"
