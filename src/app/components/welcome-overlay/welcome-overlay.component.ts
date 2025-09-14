import { Component, OnInit, HostListener, Input, Output, EventEmitter } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-welcome-overlay',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './welcome-overlay.component.html',
  styleUrls: ['./welcome-overlay.component.scss']
})
export class WelcomeOverlayComponent implements OnInit {
  @Input() showOverlay: boolean = true;
  @Output() overlayClosed = new EventEmitter<void>();

  ngOnInit(): void {
    // Check if user has seen the welcome screen before
    const hasSeenWelcome = localStorage.getItem('hasSeenWelcome');
    if (hasSeenWelcome === 'true') {
      this.showOverlay = false;
    }
  }

  @HostListener('window:showWelcomeOverlay', ['$event'])
  onShowWelcomeOverlay(): void {
    this.showOverlay = true;
  }

  beginJourney(): void {
    // Mark that user has seen the welcome screen
    localStorage.setItem('hasSeenWelcome', 'true');
    this.showOverlay = false;
    this.overlayClosed.emit();
  }

  skipWelcome(): void {
    // Allow skipping without marking as seen (will show again next time)
    this.showOverlay = false;
    this.overlayClosed.emit();
  }

  // Method to show overlay programmatically
  showOverlayManually(): void {
    this.showOverlay = true;
  }
}
