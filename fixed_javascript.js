// ===== BID ACCEPTANCE JAVASCRIPT =====

// Function to accept bid
async function acceptBid(bidId) {
    if (!confirm('Are you sure you want to accept this bid?')) {
        return;
    }
    
    try {
        // Get CSRF token from multiple sources
        const csrfToken = (document.querySelector('[name=csrfmiddlewaretoken]') && 
                          document.querySelector('[name=csrfmiddlewaretoken]').value) || 
                          getCookie('csrftoken') || 
                          (document.querySelector('meta[name="csrf-token"]') && 
                           document.querySelector('meta[name="csrf-token"]').getAttribute('content'));
        
        console.log('CSRF Token:', csrfToken);
        console.log('Bid ID:', bidId);
        
        const response = await fetch(`/api/bids/${bidId}/accept/`, {
            method: 'POST',
            headers: {
                'X-Requested-With': 'XMLHttpRequest',
                'X-CSRFToken': csrfToken
            }
        });
        
        console.log('Response status:', response.status);
        const result = await response.json();
        console.log('Response data:', result);
        
        if (result.success) {
            alert(result.message);
            // Remove modal and reload page
            const modal = document.getElementById('bidsModal');
            if (modal) modal.remove();
            window.location.reload();
        } else {
            // Show detailed error message
            console.error('Bid acceptance error:', result);
            alert('Error: ' + (result.error || 'Failed to accept bid'));
        }
    } catch (error) {
        console.error('Network error:', error);
        alert('An error occurred while accepting the bid. Please try again.');
    }
}

// Function to verify work submission
async function verifyWork(submissionId, action) {
    if (!confirm(`Are you sure you want to ${action} this work submission?`)) {
        return;
    }
    
    try {
        // Get CSRF token
        const csrfToken = (document.querySelector('[name=csrfmiddlewaretoken]') && 
                          document.querySelector('[name=csrfmiddlewaretoken]').value) || 
                          getCookie('csrftoken') || 
                          (document.querySelector('meta[name="csrf-token"]') && 
                           document.querySelector('meta[name="csrf-token"]').getAttribute('content'));
        
        console.log('CSRF Token:', csrfToken);
        console.log('Submission ID:', submissionId);
        console.log('Action:', action);
        
        const response = await fetch(`/api/submissions/${submissionId}/verify/`, {
            method: 'POST',
            headers: {
                'X-Requested-With': 'XMLHttpRequest',
                'X-CSRFToken': csrfToken,
                'Content-Type': 'application/x-www-form-urlencoded',
            },
            body: `action=${action}`
        });
        
        console.log('Response status:', response.status);
        const result = await response.json();
        console.log('Response data:', result);
        
        if (result.success) {
            alert(result.message);
            window.location.reload();
        } else {
            console.error('Work verification error:', result);
            alert('Error: ' + (result.error || 'Failed to verify work'));
        }
    } catch (error) {
        console.error('Network error:', error);
        alert('An error occurred while verifying work. Please try again.');
    }
}

// Function to view bids for a job
async function viewBids(jobId) {
    try {
        const response = await fetch(`/api/jobs/${jobId}/`);
        const job = await response.json();
        
        // Create modal
        const modal = document.createElement('div');
        modal.id = 'bidsModal';
        modal.className = 'fixed inset-0 bg-black/50 flex items-center justify-center z-50';
        modal.innerHTML = `
            <div class="glass-effect rounded-2xl p-8 max-w-2xl w-full mx-4 max-h-[80vh] flex flex-col">
                <div class="flex justify-between items-center mb-6">
                    <h3 class="text-2xl font-bold text-white">
                        <i class="fas fa-gavel mr-2"></i>Bids for Job #${job.id}
                    </h3>
                    <button onclick="this.closest('.fixed').remove()" class="text-white/60 hover:text-white">
                        <i class="fas fa-times"></i>
                    </button>
                </div>
                <div class="flex-1 overflow-y-auto">
                    ${job.bids.length > 0 ? job.bids.map(bid => `
                        <div class="glass-effect rounded-lg p-4 mb-4 text-white">
                            <div class="flex justify-between items-start">
                                <div class="flex-1">
                                    <div class="flex items-center mb-2">
                                        <h4 class="font-bold text-lg">Bid #${bid.id}</h4>
                                        <span class="ml-2 px-2 py-1 rounded text-xs
                                            ${bid.status === 0 ? 'bg-yellow-500/20 text-yellow-300' : bid.status === 1 ? 'bg-green-500/20 text-green-300' : 'bg-red-500/20 text-red-300'}">
                                            ${bid.status === 0 ? 'Pending' : bid.status === 1 ? 'Accepted' : 'Rejected'}
                                        </span>
                                    </div>
                                    <div class="text-sm text-white/80">
                                        <div class="mb-1">Operator: ${bid.operator}</div>
                                        <div class="mb-1">Bid Amount: <span class="font-bold">${bid.bid_amount} ETH</span></div>
                                        <div>Est. Completion: ${new Date(bid.estimated_completion_time).toLocaleString()}</div>
                                    </div>
                                </div>
                                <div class="text-right ml-4">
                                    ${bid.status === 0 ? `
                                        <button onclick="acceptBid(${bid.id})" class="glass-effect bg-green-500/20 hover:bg-green-500/30 text-white font-bold py-2 px-4 rounded transition">
                                            <i class="fas fa-check mr-2"></i>Accept Bid
                                        </button>
                                    ` : bid.status === 1 ? `
                                        <span class="text-green-300">Accepted</span>
                                    ` : `
                                        <span class="text-red-300">Rejected</span>
                                    `}
                                </div>
                            </div>
                        </div>
                    `).join('') : '<p class="text-white/60">No bids placed yet.</p>'}
                </div>
            </div>
        `;
        
        document.body.appendChild(modal);
        
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred while loading bids. Please try again.');
    }
}

// Helper function to get CSRF token
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// ===== USAGE INSTRUCTIONS =====
/*
Replace these onclick attributes in your HTML:

FROM:
<button onclick="verifyWork({{ submission.id }}, 'approve')">
<button onclick="verifyWork({{ submission.id }}, 'reject')">
<button onclick="viewBids({{ job.id }})">

TO:
<button onclick="verifyWork(${ submission.id }, 'approve')">
<button onclick="verifyWork(${ submission.id }, 'reject')">
<button onclick="viewBids(${ job.id })">

The issue was double braces {{ instead of single braces { in Django templates.
*/
