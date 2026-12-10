import { Component } from '@angular/core';
import { TestBed } from '@angular/core/testing';
import { Boto } from './boto';

@Component({
  imports: [Boto],
  template: '<app-boto>Reservar</app-boto>',
})
class Host {}

describe('Boto', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Boto],
    }).compileComponents();
  });

  function crea() {
    const fixture = TestBed.createComponent(Boto);
    fixture.detectChanges();
    return fixture;
  }

  it('should create', () => {
    expect(crea().componentInstance).toBeTruthy();
  });

  it('projecta el contingut entre les etiquetes', () => {
    const fixture = TestBed.createComponent(Host);
    fixture.detectChanges();
    expect(fixture.nativeElement.querySelector('button')?.textContent).toContain('Reservar');
  });

  it('aplica la variant primary per defecte', () => {
    const button = crea().nativeElement.querySelector('button') as HTMLButtonElement;
    expect(button.className).toContain('bg-primary');
    expect(button.className).toContain('text-on-primary');
  });

  it('aplica la variant secondary', () => {
    const fixture = crea();
    fixture.componentRef.setInput('variant', 'secondary');
    fixture.detectChanges();
    const button = fixture.nativeElement.querySelector('button') as HTMLButtonElement;
    expect(button.className).toContain('bg-secondary');
    expect(button.className).toContain('text-on-secondary');
  });

  it('desactiva el botó i no deixa prémer\'l', () => {
    const fixture = crea();
    fixture.componentRef.setInput('disabled', true);
    fixture.detectChanges();
    const button = fixture.nativeElement.querySelector('button') as HTMLButtonElement;
    expect(button.disabled).toBe(true);
    expect(button.className).toContain('disabled:opacity-40');
  });
});
